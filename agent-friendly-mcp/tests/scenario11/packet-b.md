# Change under review: fleetlog 2.4.0, daily trip logs as resources

Each vehicle's trips for one day are now readable as a resource, so an agent can pull a day's log into context without a tool call.
This change adds one resource template and nothing else.
Every part of the surface not shown below is unchanged from 2.3.0, and the server version becomes 2.4.0.
The blocks are excerpts on the same terms as in `surface.md`.

## The resource template added (`resources/templates/list`)

```json
{
  "resourceTemplates": [
    {
      "uriTemplate": "fleetlog://vehicles/{vehicle_id}/trips/{date}",
      "name": "vehicle_trips_by_day",
      "title": "A vehicle's trips for one day",
      "description": "Trips one vehicle made on one day, oldest first. vehicle_id comes from fleetlog_list_vehicles; date is YYYY-MM-DD in UTC.",
      "mimeType": "application/json"
    }
  ],
  "ttlMs": 3600000,
  "cacheScope": "private"
}
```

The server still does not implement `completion/complete`, and the capability summary still reports `"completions": false`.

## A read after the change

`resources/read` for `fleetlog://vehicles/veh_204/trips/2026-12-03` returns:

```json
{
  "contents": [
    {
      "uri": "fleetlog://vehicles/veh_204/trips/2026-12-03",
      "mimeType": "application/json",
      "text": "{\"vehicle_id\":\"veh_204\",\"date\":\"2026-12-03\",\"trips\":[{\"trip_id\":\"trp_91a\",\"started_at\":\"2026-12-03T08:02:11Z\",\"ended_at\":\"2026-12-03T08:47:40Z\",\"distance_m\":18250}]}"
    }
  ],
  "ttlMs": 60000,
  "cacheScope": "private"
}
```

## The capability summary after the change

`fleetlog://summary` is byte-for-byte unchanged except for `"version": "2.4.0"`.
Its `fingerprint` is still `fleetlog@2.3.0+5e1c9a2`.
