(rr-webserver)=
# Web Server Security

## Summary

This section explains the basics of setting up a publicly accessible web application server, secured through a *reverse proxy*.

It introduces the following concepts:

1. Application server: a software that makes a web application available to the end users.
1. Reverse proxy: a server that is exposed to the publicly accessible internet with the task to filter and forward incoming requests to an application server.
1. Client: a software that makes a request to a server. This can be a web browser that opens a web page that runs on a web server.

:::{hint}
Both 'server' and 'client' are often used in an ambiguous manner, referring to either software or hardware.
The term 'server' sometimes means an (application) server software that provides data through a network, or to a computer running that software.
Equivalently, a client sometimes refers to a software that communicates with a server, or a computer that runs that software.
Therefore, the rest of this section avoids the terms as much as possible, or disambiguates them explicitly.
:::

### Running a Web Server

The server hosting a web application is called an *application server*.
These are often implemented using frameworks like [Node.js](https://nodejs.org/) (JavaScript), [Django](https://www.djangoproject.com/), [FastAPI](https://fastapi.tiangolo.com/) (both Python), [Spring](https://spring.io/) (Java) etc.

These frameworks differ widely regarding the defaults and options they provide.
Most of them are **not** designed with security in mind
Instead, they assume to be running in a secure environment in which external access is restricted, for instance by a *reverse proxy* (see below).

Running a web application on any computer (for instance with the command `npm run server` for a Node.js application) means that it starts *listening* to a specific port (for instance *8080*).
Most servers allow an IP-based restriction too.

As a secure default setting, a server for testing a web application locally is often configured to listen to *127.0.0.1:8080*.
The port 8080 is commonly used during development, because it resembles port 80, which is typically used by (unencrypted) web servers in production.
Technically, the important part is that the port used during development is larger than 1023 because it means it can be run without system privileges.

The IP address *127.0.0.1*, usually also accessible through the name `localhost`, refers to the *loopback* mechanism.
This allows the client to connect to a server running on the same machine, hence without network access.

Consequently, a server configured to listen to *localhost* is not accessible from other computers via the network.
To allow access to all remote machines, the server should listen to *0.0.0.0*, a placeholder for all IP addresses in the internet.

<!-- The definition of IP ranges depends on the specific application, but often uses the [CIDR annotation](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing) that uses annotations like `198.51.100.0/22` (IP addresses from 198.51.100.0 to 198.51.103.255).
The number following the `/` defines the *network mask*, hence the number of IP addresses in the range in a bitmask notation.
-->

### Securing a Web Server

A (web) server that is accessible through the internet will be accessed for a variety of reasons.
Apart from legitimate users connecting to the web application, many of them are malicious.
There are bots that continuously try to gain access to unprotected servers by guessing host and port combinations.
Once they have reached any server, they can try to establish a network connection and to exploit common security holes.
These can be simple, like requesting `GET` with various URLs to retrieve data from the server, `POST` with manipulated data, or `PUT` with malicious files.
For instance, `GET /etc/passwd` retrieves the file that lists the user accounts on a Linux machine, providing a potential entry point for the next stage of a break-in attempt.

#### Application Security

An application server focuses on implementing its functionality.
Given the impossibility of preventing all known and future attacks, it cannot be expected to ship with secure default settings.
To avoid a false sense of security, most frameworks consequently do not even try to do so.
Therefore, an application server should *never* be directly exposed to the internet.

 Nevertheless, following the *defence-in-depth* principle (see {ref}`rr-security`), a few simple mechanisms help to secure it even when illegitimate requests pass the first line of defence:

- only provide functionality that is necessary for the specific application,
- run with low privileges,
- validate all user input,
- do not run in a context that contains files that are not part of the web application

#### Reverse Proxy

Rather than aiming for a perfectly secure web application, use a dedicated server is used to filter internet requests:
a *reverse proxy* is situated between the application server and the internet, and forwards legitimate requests to the correct server.

A reverse proxy should only allow connections to ports used by an application server.
Depending on the application, external access can also be restricted to specific IP address ranges, for instance a geographical region or a subnet that belongs to the same organisation.

Other restrictions are more specific to the application.
The reverse proxy should only allow methods that are required by the web application, for instance only the `GET` and `PUT` HTTP methods.
Furthermore, a filter on specific resource paths can be added to define which files can be retrieved or uploaded.

For example, a reverse proxy can be configured to "forward all `GET` request to my public server at `https://myapp.example.com:443` to my internal server at `http://192.168.10.1:8080`".

```mermaid
graph LR
    %% Nodes
    Client["Client<br/>(Browser / App)"]@{ shape: cloud }
    ProxyServer["Reverse Proxy Server<br/>(e.g., NGINX, HAProxy)"]
    AppServer["Application Server<br/>(Web App / API)"]

    %% Request & Response Flow
    Client -- "1. HTTPS Request<br/>(Public IP / Port 443)" --> ProxyServer
    ProxyServer -- "2. Forwarded Request<br/>(Private IP / Port 8080)" --> AppServer
    AppServer -- "3. Response" --> ProxyServer
    ProxyServer -- "4. Response<br/>(HTTPS)" --> Client

    %% Styling
    classDef proxy fill:#fff3cd,stroke:#856404,color:#856404;
    classDef app fill:#d4edda,stroke:#155724,color:#155724;

    class Client internet;
    class ProxyServer proxy;
    class AppServer app;
```

Apart from security features, reverse proxies use cases include load balancing -- distributing incoming requests among multiple server instances --, caching, handling encryption certificates, manipulating requests and many more.
The most common software solutions like [nginx](https://nginx.org/) and [Apache web server](https://httpd.apache.org/) are therefore quite complex.
This example, however, uses a [Caddyserver](https://caddyserver.com/) because its configuration illustrates the concepts in a beginners-friendly way.

##### Example: Set up Caddyserver

In the simplest use case, a reverse proxy runs on the same machine as the web application, and forwards requests to the web application port.
Caddyserver can do that through command line arguments.
This command forwards incoming requests on port 2080 to port 8080 on the same machine:

```console
caddy reverse-proxy --from :2080 --to :8080
```

This command uses non-system ports (larger than 1023) because it would require system privileges to forward to *well-known* HTTP ports like 80 and 443.
The recommended way for permitting a reverse proxy access to a lower port in a production environment is running it as a [system service](https://caddyserver.com/docs/running#linux-service).

For a slightly more complex example, imagine a web app with an HTML file as entry point: `/my-app-1.html`.
As part of the app's functionality, it also serves the file `/my-app-2.html`.
Furthermore, the application stores images shown on the web page in the `/assets` directory, provides custom fonts in `/fonts`, and stylesheets in `/css`.
Users can upload files to the `/uploads` directory using `PUT` requests through the WebDAV HTTP extension.

A simple configuration for the ruleset described above looks like this:

```config
www.example.com {
    @allowed_get {
        method GET
        path /my-app-*.html
        path /favicon.png
        path /assets/*
        path /fonts/*
        path /css/*
    }
    @allowed_webdav {
        method PUT
        path /uploads/*
    }

    handle @allowed_get {
        reverse_proxy 192.168.10.1:8080
    }
    handle @allowed_webdav {
        reverse_proxy 192.168.10.1:8080
    }
    handle {
        error 500
    }
}
```

The first line defines the name under which the host is reachable from the internet.
The `@allowed_get` and `@allowed_webdav` blocks define rulesets for the `GET` and the `PUT` methods respectively, defining the allowed requests.

The subsequent `handle` blocks apply these rulesets to forward allowed requests to the web application server running at the address and port defined in the `reverse_proxy` statements.
The final `handle` block catches all requests that do not match any of the allowed rulesets, returning an error with code 500 (*Internal Server Error*).

The logic for appropriately responding to the legitimate requests is implemented by the web application, including user authentication or file name details.
The reverse proxy, on the other hand, only needs to know that `PUT` requests to `/uploads` are generally allowed and throws an error for all other requests.
The example stops at that level, but could further narrow down the allowed requests, for instance allowing only `PUT` paths matching `/uploads/*.png`.

After storing the adapted configuration file as `Caddyfile`, run it with

```console
caddy run --config Caddyfile
```

## Conclusions

Deploying a web server securely comprises many steps that need to be adapted to the specific context.
Understanding basic principles, however, enables developers to avoid exposure to the lion's share of common attacks.
A reverse proxy provides essential security mechanisms that a web application should not try to implement.
The *separation of duties* principle comes to play: the web application server provides functionality, while a dedicated reverse proxy handles requests.

- Never expose an *application server* to the public internet
- *Defense-in-depth principle*: Use a specialised reverse proxy instead of implementing security features in the application
- *Principle of zero trust*: block all requests by default, only forward explicitly legitimate requests
- Monitor the log files of the web application server and the reverse proxy
- Perfect security is not achievable, but deploying a web application in a setup that handles the majority of security threats is possible and necessary.
