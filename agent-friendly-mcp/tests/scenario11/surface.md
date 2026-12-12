# fleetlog MCP server: surface at 2.3.0

This is the agent-visible surface of `fleetlog` before the change under review.
The server is stdio-only and targets MCP 2026-07-28.
It has the three tools and the one resource shown here, no prompts, and no resource templates.

The blocks below are excerpts.
Tool results show `isError` and `structuredContent` only; on the wire each also carries `resultType`, a `content` text block, and, on errors, a `request_id`.
`server/discover`, the per-tool error catalog, and the cursor rules for `fleetlog_list_vehicles` exist and are not shown.
All of that was reviewed at 2.3.0 and found conformant, and none of it is part of the change under review.

## Capability summary (resource `fleetlog://summary`)

```json
{
  "server": "fleetlog",
  "version": "2.3.0",
  "does": "Lists one fleet's vehicles and assigns drivers to them.",
  "does_not": "No route planning, no maintenance scheduling, no billing.",
  "protocol": "2026-07-28",
  "prerequisites": "FLEETLOG_TOKEN in the server environment; scopes fleet:read and fleet:assign.",
  "transport": "stdio",
  "fingerprint": "fleetlog@2.3.0+5e1c9a2",
  "covers": ["tools", "resources", "resource_templates", "prompts", "completion_support", "subscription_support", "negotiated_capabilities", "error_codes", "summary"],
  "negotiated_capabilities": {"completions": false, "subscriptions": false, "tasks": false},
  "error_codes": ["driver_not_found", "vehicle_not_found", "vehicle_offline", "timeout", "invalid_field", "unauthorized", "forbidden", "rate_limited"]
}
```

## Tools

```json
[
  {
    "name": "fleetlog_list_vehicles",
    "title": "List vehicles",
    "description": "List the fleet's vehicles with their current driver.\n\nWhen to use: you need a vehicle_id, or want to see who drives what.",
    "inputSchema": {
      "type": "object",
      "properties": {
        "cursor": {"type": "string", "description": "Opaque cursor from a previous page."},
        "limit": {"type": "integer", "minimum": 1, "maximum": 100, "default": 25}
      },
      "additionalProperties": false
    },
    "outputSchema": {
      "type": "object",
      "properties": {
        "vehicles": {"type": "array", "items": {"type": "object", "properties": {"vehicle_id": {"type": "string"}, "label": {"type": "string"}, "driver_id": {"type": "string"}}, "required": ["vehicle_id", "label"], "additionalProperties": false}},
        "next_cursor": {"type": "string"}
      },
      "required": ["vehicles"],
      "additionalProperties": false
    },
    "annotations": {"readOnlyHint": true, "openWorldHint": false}
  },
  {
    "name": "fleetlog_get_assignment",
    "title": "Get an assignment",
    "description": "Return one driver assignment and its state.\n\nWhen to use: you hold an assignment_id and need to know whether it has taken effect.",
    "inputSchema": {
      "type": "object",
      "properties": {"assignment_id": {"type": "string", "description": "Id returned by fleetlog_assign_driver, e.g. \"asg_7Qm2\"."}},
      "required": ["assignment_id"],
      "additionalProperties": false
    },
    "outputSchema": {
      "type": "object",
      "properties": {
        "assignment_id": {"type": "string"},
        "vehicle_id": {"type": "string"},
        "driver_id": {"type": "string"},
        "status": {"type": "string", "enum": ["applied", "pending_verification", "rejected"]}
      },
      "required": ["assignment_id", "vehicle_id", "driver_id", "status"],
      "additionalProperties": false
    },
    "annotations": {"readOnlyHint": true, "openWorldHint": false}
  },
  {
    "name": "fleetlog_assign_driver",
    "title": "Assign a driver to a vehicle",
    "description": "Assign a driver to a vehicle, replacing the current driver.\n\nWhen to use: the user names a driver and a vehicle and wants the assignment made. Get ids from fleetlog_list_vehicles first.",
    "inputSchema": {
      "type": "object",
      "properties": {
        "vehicle_id": {"type": "string", "description": "From fleetlog_list_vehicles, e.g. \"veh_204\"."},
        "driver_id": {"type": "string", "description": "Driver id, e.g. \"drv_88\"."}
      },
      "required": ["vehicle_id", "driver_id"],
      "additionalProperties": false
    },
    "outputSchema": {
      "type": "object",
      "properties": {
        "assigned": {"type": "boolean"},
        "assignment_id": {"type": "string"}
      },
      "required": ["assigned", "assignment_id"],
      "additionalProperties": false
    },
    "annotations": {"readOnlyHint": false, "destructiveHint": true, "idempotentHint": true, "openWorldHint": false}
  }
]
```

At 2.3.0 the tool waits for the vehicle to confirm before it returns.
A successful `fleetlog_assign_driver` call returns:

```json
{"isError": false, "structuredContent": {"assigned": true, "assignment_id": "asg_7Qm2"}}
```

## Resources

The only resource is `fleetlog://summary`, shown above.
There are no resource templates and no prompts.
The fleet's vehicles change daily as units are added and retired.
