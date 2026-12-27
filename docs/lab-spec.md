# CloudNotes request path

`notes.example` → gateway → `notes-api` backend group over TCP port `8080`

- `notes.example` has an A record. It must point to the gateway address, `192.0.2.20`.
- The gateway must send traffic to the backend group and port shown above.
- Each entry in the `backends` list describes one app server. Give each server a unique `id`. The allowed zones are `zone-a` and `zone-b`. At least one backend must remain when either zone is removed from the list.

The address is a documentation example. The checks read local files and simulate zone loss; they do not resolve public DNS, open a port, or start a server.
