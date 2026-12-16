# Lab 5 · DNS and Web in Packet Tracer

## Problem

Follow the path from a hostname to a Web response. Identify which replies establish name resolution and which packets belong to the application service.

## Solution

Open the [archived topology](main.pkt). Review the host's addressing and configured DNS resolver, then use the topology's browser with a configured hostname. In Simulation mode, inspect the name lookup, the TCP connection, and the Web request in that order. Check the DNS answer against the destination address of the client connection.

```mermaid
flowchart LR
    client["Client has a hostname"] --> dns["Resolve the name with DNS"]
    dns --> tcp["Connect to the server address"]
    tcp --> web["Request the page"]
    web --> response["Inspect the response"]
```
