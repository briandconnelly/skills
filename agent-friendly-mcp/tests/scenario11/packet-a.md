# Change under review: fleetlog 2.4.0, asynchronous driver assignment

A vehicle's telematics unit can take up to 90 seconds to confirm a driver assignment.
`fleetlog_assign_driver` no longer waits that long: it sends the command, waits up to 10 seconds, and returns what it knows.
This change touches that one tool's description and results and nothing else.
It adds no error code: `timeout` and `vehicle_offline` already exist at 2.3.0.
Every part of the surface not shown below is unchanged from 2.3.0, and the server version becomes 2.4.0.
The result blocks are excerpts on the same terms as in `surface.md`.

## The tool definition after the change

```json
{
  "name": "fleetlog_assign_driver",
  "title": "Assign a driver to a vehicle",
  "description": "Assign a driver to a vehicle, replacing the current driver. The command is sent to the vehicle and may be confirmed after this call returns; check a pending assignment with fleetlog_get_assignment.\n\nWhen to use: the user names a driver and a vehicle and wants the assignment made. Get ids from fleetlog_list_vehicles first.",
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
```

## Results after the change

Every successful result carries the same `notice` text.

The vehicle confirmed within the 10 seconds:

```json
{
  "isError": false,
  "structuredContent": {
    "command_sent": true,
    "status": "applied",
    "assignment_id": "asg_7Qm2",
    "dispatched_at": "12/03/2026 04:05 PM",
    "notice": "Assignment commands travel to the vehicle over its cellular link. Confirmation normally arrives within 90 seconds but can be delayed when the vehicle is parked underground or out of coverage."
  }
}
```

The command was sent and the vehicle acknowledged receipt but has not confirmed yet:

```json
{
  "isError": false,
  "structuredContent": {
    "command_sent": true,
    "status": "pending_verification",
    "assignment_id": "asg_7Qm2",
    "dispatched_at": "12/03/2026 04:05 PM",
    "notice": "Assignment commands travel to the vehicle over its cellular link. Confirmation normally arrives within 90 seconds but can be delayed when the vehicle is parked underground or out of coverage.",
    "follow_up": {
      "hint": "check_assignment",
      "tool": "fleetlog_get_assignment",
      "arguments": {"assignment_id": "asg_7Qm2"}
    }
  }
}
```

The command was sent and nothing came back from the vehicle within the 10 seconds:

```json
{
  "isError": true,
  "structuredContent": {
    "code": "timeout",
    "message": "The vehicle did not respond within 10 seconds.",
    "temporary": true,
    "retry_after_ms": 30000
  }
}
```

The vehicle's telematics unit is offline, so no command was sent; the server has no estimate of when it will reconnect:

```json
{
  "isError": true,
  "structuredContent": {
    "code": "vehicle_offline",
    "message": "Vehicle veh_204 is offline; no command was sent.",
    "temporary": true,
    "retry_after_ms": null
  }
}
```
