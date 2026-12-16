# Lab 6 · TCP sockets

## Problem

Build a server that accepts TCP clients, reads a text request and returns its uppercase form. The connection ends when the message is `exit`.

## Solution

The server assigns each accepted connection to a thread. The intended framing uses a 64-byte, space-padded UTF-8 length header followed by the payload. The handler reads a message, folds the text to uppercase, returns it and closes the connection after the exit command.

![The actual server handler returns HELLO and EXIT during a loopback run](sample.png)

The capture uses the program's server handler with a loopback test client. The archive's send functions subtract the payload length when padding the header. Its receivers also use a single `recv` for each part, so the pair can misread frames when bytes arrive together or split across reads.

[Server](server.py) · [Client](client.py)
