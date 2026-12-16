# Computer Network Labs

Three Computer Networks lab submissions from Amirkabir University of Technology.

| Lab | Question | Evidence to inspect |
| --- | --- | --- |
| [5 · DNS and Web](lab-05/) | How does a URL's hostname become a connection to the correct web server? | The DNS answer and the destination address on the following connection. |
| [6 · TCP sockets](lab-06-sockets/) | How do a client and server agree where a message begins and ends? | The length header, uppercase reply and the exchange that closes the connection. |
| [9 · NAT and DHCP](lab-09-addressing/) | How does a host obtain a local IPv4 configuration, and how can its traffic cross an addressing boundary? | A DHCP lease and a separate NAT translation seen in Packet Tracer. |

Open the `.pkt` files in Cisco Packet Tracer. For the Python exercise, run `python server.py` and then `python client.py` from the lab 6 directory in two terminals. The lab uses TCP port 8080.
