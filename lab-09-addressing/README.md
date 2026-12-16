# Lab 9 · NAT and DHCP

## NAT problem and solution

Share connectivity across an inside and an outside network by changing the address seen across the boundary. The [NAT topology](lab9-nat.pkt) preserves the coursework setup for static mapping and pool-based translation. Follow the inside and outside interfaces first. Send traffic between the simulated hosts and inspect the corresponding translation entry and packet addresses.

![NAT simulation topology from the original lab report](nat-topology.png)

## DHCP problem and solution

Supply host IPv4 settings automatically. In the [DHCP topology](lab9-dhcp.pkt), hosts share a switch and obtain network settings from the router's address pool. Start a client in automatic mode and follow the discover, offer, request and acknowledgement. Confirm that its assigned address, mask and gateway match the pool in the simulated network.

![DHCP simulation with the router, switch and clients from the original lab report](dhcp-topology.png)
