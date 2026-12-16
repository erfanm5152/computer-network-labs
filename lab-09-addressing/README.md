# Lab 9 · NAT and DHCP

## What changes in each exercise

```mermaid
flowchart TB
    subgraph DHCP["DHCP · Host configuration"]
        request["Client requests IPv4 settings"] --> lease["Router offers and acknowledges a lease"]
        lease --> host["Client applies its address, mask and gateway"]
    end
    subgraph NAT["NAT · Address translation at the router"]
        inside["Packet enters from the inside network"] --> table["Router matches a translation"]
        table --> outside["Translated address appears on the outside packet"]
    end
```

Read the two Packet Tracer projects independently. The DHCP exercise updates the simulated host's configuration. The NAT exercise demonstrates the addresses used on opposite sides of the simulated router.

## NAT problem and solution

Share connectivity across an inside and an outside network by changing the address seen across the boundary. The [NAT topology](lab9-nat.pkt) preserves the coursework setup for static mapping and pool-based translation. Follow the inside and outside interfaces first. Send traffic between the simulated hosts and inspect the corresponding translation entry and packet addresses.

![NAT simulation topology from the original lab report](nat-topology.png)

## DHCP problem and solution

Supply host IPv4 settings automatically. In the [DHCP topology](lab9-dhcp.pkt), hosts share a switch and obtain network settings from the router's address pool. Start a client in automatic mode and follow the discover, offer, request and acknowledgement. Confirm that its assigned address, mask and gateway match the pool in the simulated network.

![DHCP simulation with the router, switch and clients from the original lab report](dhcp-topology.png)
