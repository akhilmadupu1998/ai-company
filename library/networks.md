---
name: networks
roles: devops-security
use-when: home or office networks, routers, VPN and DNS
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## Network & IP Planning
- Avoid `192.168.1.0/24` when using VPNs; it often collides with hotels, offices, and ISP routers.
- Use non-overlapping `/24` subnets: `.1` for gateway, `.2–.49` for static/reserved gear, `.50–.240` for dynamic DHCP.
- Use `.home.arpa` for local names; avoid `.local` (mDNS conflict) and disable duplicate DHCP on secondary APs.
- Prefer wired Ethernet backhaul for access points and label both ends of each cable.
- Keep a same-room or out-of-band console path before changing management VLANs, trunks, or default firewall policies.
## VLANs & Firewall Rules
- Separate Trusted (10), IoT (20), Servers (30), Guest (40), and Management (99) onto distinct VLANs.
- Set switch-to-router and switch-to-AP links as tagged trunks; set end-device ports as untagged access ports.
- Use an unused native VLAN (e.g., 999) on trunks so untagged traffic cannot land in the management VLAN.
- VLANs do not isolate by themselves: add default-deny inter-VLAN rules immediately after creating them.
- Place `allow port 53` to your local DNS server before any RFC1918 block rule so IoT/guest DNS still works.
- Never expose gateway, switch, AP, NAS, or DNS admin interfaces to Guest, IoT, or the public internet.
## Local DNS & WireGuard VPN
- Assign a static IP or DHCP reservation to your local DNS filter before pointing clients at it; test one client first.
- Use `dig @<dns-ip>` and `pihole -q` / `-w` / `-g` to test, whitelist, and refresh lists; use `127.0.0.1#5053` for local DoH.
- Keep a documented DNS fallback during rollout, or run a second local resolver instead of a public fallback for strict blocking.
- For WireGuard (UDP 51820), give every peer a unique keypair (`umask 077`, mode `600`) and enable `net.ipv4.ip_forward=1`.
- Scope `iptables` forwarding to `wg0` rather than a blanket `FORWARD ACCEPT`, and set `PersistentKeepalive = 25` on mobile clients.
- Use split-tunnel `AllowedIPs` for home subnets unless full-tunnel is needed, and verify tunnels with `wg show`.
## Router, Link & BGP Checks
- Before applying configs, check for destructive commands (`reload`, `erase`), duplicate IPs, overlapping subnets, and VTY `access-class` + SSH-only.
- Remember Cisco IOS ACLs use wildcard masks (`0.0.0.255` for `/24`), apply `in`/`out` intentionally, and save `running-config` to `startup-config` only after validation.
- For link issues (`ip -s link`, `ethtool`, `show interfaces`), compare counter deltas over time on both ends; never mix fixed duplex with auto-negotiation.
- Treat incrementing CRCs or input errors as cable, optic, or duplex issues, and output drops as congestion before blaming cables.
- For BGP (`show bgp summary`, `show bgp neighbors`), `Active` means TCP is failing (check routing/ACLs); use `_ASN_` token boundaries in regex.
- Never disable ACLs or firewall rules to test reachability; read hit counters, logs, and route tables first, and keep BGP resets in change windows.
- Scripts that log in to devices (Netmiko): read-only `show` commands first, a small named list of devices, timeouts, few at once, passwords from `getpass` or a vault. Changing or saving a config needs the Owner's yes.
## Check before done
- Confirm management UIs, SSH, and DNS admin pages are unreachable from Guest, IoT, and the public internet.
- Verify DHCP lease, local `.home.arpa` resolution, and inter-VLAN isolation from a test client.
- Confirm interface error counters are not incrementing and WireGuard shows a recent handshake.
- Document rollback steps in the target platform's syntax before saving configuration changes.
