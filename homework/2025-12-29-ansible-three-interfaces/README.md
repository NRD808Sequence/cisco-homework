# Three Interfaces, One Router, Automated with Ansible

Nikolas · Cisco class · week of 2025-12-29

**The assignment:** configure three interfaces, diagram the config, automate it with Ansible with help from an AI assistant, generate a playbook and put it in a repo.

## 1. My diagram

![Router with three networks: EIGRP, OSPF and BGP](diagram.jpg)

Visio file: [diagram.vsdx](diagram.vsdx)

## 2. Addressing plan

The router is a Cisco 8201-24H8FH.

| Network | Protocol | Router interface IP | Playbook interface |
|---|---|---|---|
| 169.254.90.12/30 (VPN) | BGP, AS 65501 | 169.254.90.13 | HundredGigE0/0/0/0 |
| 10.30.0.0/16 | OSPF, area 1 | 10.30.0.1 | HundredGigE0/0/0/1 |
| 192.168.50.0/24 | EIGRP, AS 20 | 192.168.50.1 | HundredGigE0/0/0/2 |

**Redistribution:** BGP and EIGRP routes go into OSPF. OSPF does not send routes back to either one.

**Protection:** the BGP link uses IPsec with IKEv2, SHA-256 and group 14.

## 3. The playbook

File: [playbook.yml](playbook.yml)

It configures the three interfaces, then BGP, OSPF, EIGRP and IPsec, and finishes with `show` commands to check each one.

**Not tested on a router.** I designed the networks, and an AI assistant wrote the playbook from my requirements.

The two secrets, `vault_router_password` and `vault_ipsec_psk`, are not in this repo. They belong in an Ansible Vault file.
