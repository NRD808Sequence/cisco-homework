# KOTOR Manaan: Two Networks, One Router

Nikolas · Cisco class · 2026-12-14

## 1. Addressing plan

Two networks, one router. Both use a /24 mask, which is 255.255.255.0.

| Device | Interface | IPv4 | Mask | Gateway | MAC address | Why this one? |
|---|---|---|---|---|---|---|
| MANAAN-R1 (2811 router) | FastEthernet0/0 | 10.10.10.1 | /24 | N/A | 00E0.B06B.2201 | Republic facing router port |
| MANAAN-R1 (2811 router) | FastEthernet0/1 | 192.168.50.1 | /24 | N/A | 00E0.B06B.2202 | Sith facing router port |
| CORUSCANT-SW1 (2950 switch) | Fa0/1 router, Fa0/2 PC1, Fa0/3 PC2 | none | N/A | N/A | 0002.176B.39A0 | Layer 2 only, so no IP needed |
| KORRIBAN-SW1 (2950 switch) | Fa0/1 router, Fa0/2 PC1, Fa0/3 PC2 | none | N/A | N/A | 0002.17E4.94EB | Layer 2 only, so no IP needed |
| REPUBLIC-PC1 | FastEthernet0 | 10.10.10.11 | /24 | 10.10.10.1 | 0002.16D1.910C | Republic host |
| REPUBLIC-PC2 | FastEthernet0 | 10.10.10.12 | /24 | 10.10.10.1 | 0002.4A73.0A8D | Republic host |
| SITH-PC1 | FastEthernet0 | 192.168.50.11 | /24 | 192.168.50.1 | 0090.2B81.4706 | Sith host |
| SITH-PC2 | FastEthernet0 | 192.168.50.12 | /24 | 192.168.50.1 | 00E0.A377.E017 | Sith host |

| Network | Network ID | Usable hosts | Broadcast |
|---|---|---|---|
| Republic (Coruscant) | 10.10.10.0/24 | 10.10.10.1 to 10.10.10.254 | 10.10.10.255 |
| Sith (Korriban) | 192.168.50.0/24 | 192.168.50.1 to 192.168.50.254 | 192.168.50.255 |

**Prediction, can a Republic PC reach a Sith PC?** Before the router: no · After the router: yes · After the ACL: no

## 2. Topology and cabling

**The topology**

![the topology](KOTOR-01-the-topology.png)

**The rack**

![the rack](KOTOR-02-the-rack.png)

**The office floor**

![the office floor](KOTOR-03-the-office-floor.png)

## 3. Router: ports and routes

**R1 interfaces and routes**

![R1 interfaces and routes](KOTOR-04-R1-interfaces-and-routes.png)

## 4. Checkpoints A, B and C

**REPUBLIC-PC1 checkpoints A and B**

![REPUBLIC-PC1 checkpoints A and B](KOTOR-05-REPUBLIC-PC1-checkpoints-A-and-B.png)

**SITH-PC1 checkpoints A and B**

![SITH-PC1 checkpoints A and B](KOTOR-06-SITH-PC1-checkpoints-A-and-B.png)

**REPUBLIC-PC1 checkpoint C**

![REPUBLIC-PC1 checkpoint C](KOTOR-07-REPUBLIC-PC1-checkpoint-C.png)

**SITH-PC1 checkpoint C**

![SITH-PC1 checkpoint C](KOTOR-08-SITH-PC1-checkpoint-C.png)

## Simulation mode: ARP and ICMP

**ARP request**

![ARP request](KOTOR-09-ARP-request.png)

**Ping arriving at R1**

![ping arriving at R1](KOTOR-10-ping-arriving-at-R1.png)

**Ping leaving R1**

![ping leaving R1](KOTOR-11-ping-leaving-R1.png)

**Reply back at REPUBLIC-PC1**

![reply back at REPUBLIC-PC1](KOTOR-12-reply-back-at-REPUBLIC-PC1.png)

## 5. What happens to the packet at Manaan

This is the ping from REPUBLIC-PC1 to SITH-PC1 (pictures 10 and 11).

| | Arriving at R1 | Leaving R1 |
|---|---|---|
| Source IP | 10.10.10.11 | 10.10.10.11 (same) |
| Destination IP | 192.168.50.11 | 192.168.50.11 (same) |
| Source MAC | 0002.16D1.910C (REPUBLIC-PC1) | 00E0.B06B.2202 (R1 Fa0/1) |
| Destination MAC | 00E0.B06B.2201 (R1 Fa0/0) | 0090.2B81.4706 (SITH-PC1) |

1. **Source IP:** it stays 10.10.10.11. The router does not change it.
2. **Destination MAC:** it changes. First it is the router's MAC, then the router puts SITH-PC1's MAC on it.
3. **What the PC must know:** the destination IP and its default gateway, 10.10.10.1. It uses ARP to get the gateway's MAC. It does not need SITH-PC1's MAC.
4. **Why two router addresses:** The packet is crossing 2 networks, and the router needs an address in each one to be the gateway for both sides.

**Animation of this ping**

![animation: ping across Manaan](KOTOR-13-animation-ping-across-Manaan.gif)

## 6. Incident report

1. **Symptom:** The republic PCs could ping the other republic PC on their own side, but not their gateway or anyone on the other side (Dark Side).
2. **Observations:** Both router ports were up/up with the right IPs, but CORUSCANT-SW1 had learned the MAC of router port Fa0/1 (2202) when it should have been Fa0/0 (2201).
3. **Root cause:** This was my mistake the two router cables were swapped, so each network was plugged into the other network's gateway port.
4. **Exact change:** I moved the CORUSCANT-SW1 cable to R1 Fa0/0 and the KORRIBAN-SW1 cable to R1 Fa0/1, and did not change any IPs.
5. **Final verification:** Both gateways answered 4 out of 4, REPUBLIC-PC1 pinged SITH-PC1 4 out of 4, and tracert went through 10.10.10.1 first.

**Evidence from CORUSCANT-SW1, `show mac-address-table`:**

```
Before:  1    00e0.b06b.2202    DYNAMIC     Fa0/1    (R1 Fa0/1, the Sith port)
After:   1    00e0.b06b.2201    DYNAMIC     Fa0/1    (R1 Fa0/0, the Republic port)
```

**Evidence from REPUBLIC-PC1:**

```
Before:  ping 10.10.10.1      Sent = 4, Received = 0, Lost = 4 (100% loss)
After:   ping 10.10.10.1      Sent = 4, Received = 4, Lost = 0 (0% loss)
After:   ping 192.168.50.11   Sent = 4, Received = 4, Lost = 0 (0% loss)
```

Picture 7 is a different run of the same test. It shows 3 out of 4 because the first ping timed out, most likely while ARP was still running.

**Animation of the fault and the fix**

![animation: the two swapped cables](KOTOR-14-animation-swapped-cables.gif)

**Lab file:** `KOTOR-MANAAN-ROUTING-WORKS.pkt`

**End of the homework.**

An AI assistant helped me draft this report from my lab results.

---

# EXTRA WORK (not required): the same lab in CML

Everything above this line is the homework, done in Packet Tracer. Everything below is extra. I built the same network again in Cisco Modeling Labs (CML) to learn a second system.

**Help I had:** I typed the router addresses, CORUSCANT-SW1 and REPUBLIC-PC1. An AI assistant helped me finish the names and the other PC addresses, record the packet captures, and make the picture labels and animations.

## E1. Same network, different tool

![CML topology](EXTRA-CML-01-topology-all-green.png)

| | Packet Tracer | CML |
|---|---|---|
| Router and switches | Simulated 2811 and 2950 | Cisco IOS running as virtual devices |
| PCs | Simulated PC | Linux |
| Router ports | FastEthernet0/0 and 0/1 | Ethernet0/0 and 0/1 |
| See a PC's IP | `ipconfig` | `ip addr show eth0` |
| See a PC's ARP table | `arp -a` | `ip neigh` |
| Trace the path | `tracert` | `traceroute -n` |
| Look inside a packet | Simulation mode | Packet capture opened in Wireshark |
| Switch MAC table | `show mac-address-table` | `show mac address-table` |

The IP addresses are the same as my plan. The MAC addresses are different because these are different devices.

## E2. The three checkpoints again

**From REPUBLIC-PC1**

![CML REPUBLIC-PC1 checkpoints](EXTRA-CML-02-REPUBLIC-PC1-three-checkpoints.png)

**From SITH-PC1**

![CML SITH-PC1 checkpoints](EXTRA-CML-03-SITH-PC1-three-checkpoints.png)

## E3. Router and switches

**MANAAN-R1: ports, routes and ARP**

![CML MANAAN-R1](EXTRA-CML-04-MANAAN-R1-ports-routes-ARP.png)

**CORUSCANT-SW1: ports and MAC table**

![CML CORUSCANT-SW1](EXTRA-CML-05-CORUSCANT-SW1-ports-and-MACs.png)

**KORRIBAN-SW1: ports and MAC table**

![CML KORRIBAN-SW1](EXTRA-CML-06-KORRIBAN-SW1-ports-and-MACs.png)

## E4. One packet, captured on both sides of the router

This is what CML added for me. I could follow one exact packet, ID 45216, before and after the router.

![animation: one packet captured twice](EXTRA-CML-09-animation-one-packet-captured-twice.gif)

| | Republic side, before | Sith side, after | Changed? |
|---|---|---|---|
| Packet ID | 45216 | 45216 | No |
| Source IP | 10.10.10.11 | 10.10.10.11 | No |
| Destination IP | 192.168.50.11 | 192.168.50.11 | No |
| Source MAC | 52:54:00:f1:bd:13 (REPUBLIC-PC1) | aa:bb:cc:00:13:10 (R1 E0/1) | **Yes** |
| Destination MAC | aa:bb:cc:00:13:00 (R1 E0/0) | 52:54:00:9a:7d:69 (SITH-PC1) | **Yes** |
| TTL | 64 | 63 | **Yes**, one router crossed |

**Wireshark, Republic side**

![Wireshark Republic side](EXTRA-CML-07-Wireshark-Republic-side.png)

**Wireshark, Sith side**

![Wireshark Sith side](EXTRA-CML-08-Wireshark-Sith-side.png)

The capture files open in Wireshark: [Republic side](EXTRA-CML-republic-side.pcap) and [Sith side](EXTRA-CML-sith-side.pcap). Filter: `icmp && ip.dst == 192.168.50.11`

## E5. Where the router keeps the new MACs

Part of `show adjacency detail` on MANAAN-R1, the entry for SITH-PC1:

```rb
IP       Ethernet0/1                         192.168.50.11(7)
                                             Encap length 14
                                             5254009A7D69AABBCC0013100800
```

| Part of the long number | Meaning |
|---|---|
| 5254009A7D69 | Destination MAC: SITH-PC1 |
| AABBCC001310 | Source MAC: R1 E0/1 |
| 0800 | The packet inside is IPv4 |

The router already has the new Ethernet header ready, so it only has to put it on the packet.

## E6. A faster way to find my swapped cables

With hostnames set, `show cdp neighbors` on MANAAN-R1 says which switch is on which port:

```rb
Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
KORRIBAN-SW1     Eth 0/1           135             R S I  Linux Uni Eth 0/0
CORUSCANT-SW1    Eth 0/0           126             R S I  Linux Uni Eth 0/0
```

Here CORUSCANT is on E0/0 and KORRIBAN is on E0/1, which is correct. In my Packet Tracer fault they would have been the other way around.
