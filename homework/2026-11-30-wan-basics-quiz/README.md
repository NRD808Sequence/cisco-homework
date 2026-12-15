# WAN Basics and IP Routing: Chapter 3 Quiz

Nikolas · Cisco class · homework for 2026-11-30

**The assignment:** answer the seven-question quiz that opens Chapter 3 of the *CCNA 200-301 Official Cert Guide, Volume 1* (Odom), say why in my own words, then check the answers.

The book's questions are not copied here. Each row names the topic only.

## Score

**3 fully right, 2 half right, 2 wrong.**

| # | Topic | My answer | Result | Right answer |
|---|---|---|---|---|
| 1 | Names for a serial link | Leased circuit | ❌ | E-Line, which is an Ethernet service |
| 2 | Ethernet WAN, point to point (pick two) | Cable runs straight to R2 · Ethernet frames | Half | Cable runs to the provider · Ethernet frames |
| 3 | What a router does with the old Ethernet header | Puts the packet in a new Ethernet frame | ❌ | Never uses the old header again. The next link is PPP, not Ethernet |
| 4 | What a router looks at to route a packet | Destination IP address | ✅ | Same |
| 5 | When a host uses its default gateway | When the destination is in another subnet | ✅ | Same |
| 6 | What a routing protocol does (pick two) | Advertises routes · forwards packets | Half | Advertises routes · learns routes |
| 7 | What a PC learns from another server | DNS | ✅ | Same |

## My reasoning, in my own words

1. **Serial link:** "A leased circuit is a dedicated connection between a ISP."
2. **Ethernet WAN:** "R1 <> R2 physical ethernet is logical connection / R1 forwarding data-link frames (layer 2 protocol) to R2 makes sense."
3. **Old header:** "My thinking is the routers purpose to re-encapsulate and forward the packet to the next router"
4. **Routing decision:** "The router re-encapsulates the packet and forwards the new frame to the next hop."
5. **Default gateway:** "This makes sense since the IP address of the host is on a different subnet."
6. **Routing protocol:** "Part of the main function of a router is to advertise known routes to neighboring routers. / Forwarding IP packets based on IP addresses is what routers do best."
7. **DNS:** "DNS resolves IP addresses to name so this would make sense to learn information from other server not directly connected."

## What the misses come down to

- **Point-to-point** means only two customer sites talk. It does not mean one cable joins them.
- **Routing protocols** learn and advertise routes. **Routers** forward packets.
- A router builds a **new Layer 2 header** for each link, and its type depends on that link.

An AI assistant helped me review the misses and lay out this page.
