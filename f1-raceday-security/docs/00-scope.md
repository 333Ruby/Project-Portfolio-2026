# 00 — Scope & Objectives

## Engagement
| Item | Detail |
|---|---|
| Team | Sarie GP (fictional Formula One team — *sarie* means "fast" in Arabic) |
| Role | Head of Trackside Cyber Security |
| Window | Race weekend: Thursday setup → Sunday post-race teardown |
| Goal | Protect the confidentiality, integrity and availability (CIA) of all trackside systems |

## In scope
1. Garage network & live car telemetry
2. Team radio & communication systems
3. Trackside Wi-Fi & mobile devices
4. Pit wall & engineering control room
5. Cloud services (remote operations room, file sync)

## Out of scope
| System | Reason |
|---|---|
| FIA / race control systems | Owned and secured by the governing body |
| Circuit infrastructure (CCTV, public Wi-Fi) | Owned by the circuit operator |
| Other teams' systems | Not ours; testing them would be unauthorised access |
| Factory HQ | Covered by the factory security team (only the trackside link is in scope) |

## Trust boundaries
Points where in-scope systems meet things we don't control. Attacks often cross here.
- **Physical:** shared paddock ↔ garage (network ports, devices, people)
- **Network:** garage network ↔ FIA / race control data feeds
- **Network:** trackside ↔ factory via cloud / VPN link
- **Device:** team devices ↔ circuit or public networks

## Assumptions
- Staff use team-issued laptops and phones only
- Telemetry streams from car → garage → factory in real time
- Around 60 team members have system access trackside
- Selected team radio messages are broadcast publicly
- Physical access to the garage = potential network access unless ports are controlled

## CIA priority per area
| Area | Top priority | Why |
|---|---|---|
| Garage telemetry | Integrity | Altered data looks normal and drives wrong (possibly unsafe) race decisions |
| Team radio | Availability | A driver who can't hear "box now" or a safety call costs the race instantly |
| Trackside Wi-Fi | Confidentiality | Shared paddock full of rivals; airwaves can be sniffed or spoofed |
| Pit wall | Availability | Strategy calls happen in seconds; downtime at the wrong moment loses the race |
| Cloud services | Confidentiality | Holds designs, setups and strategy — leaks hurt the whole season |

**Pattern:** live race systems prioritise integrity and availability; stored data prioritises confidentiality.