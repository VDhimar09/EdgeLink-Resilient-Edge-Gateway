<!-- @format -->

# EdgeLink – Architecture

## Overview

EdgeLink is a small Python prototype demonstrating how an
edge data gateway can reduce unnecessary event transmission
and preserve selected events during network interruptions.

## Architecture flow

1. Incoming events – Events contain an ID, priority, message
   and timestamp.
2. Priority filter – LOW priority events are rejected.
   MEDIUM and HIGH priority events are accepted.
3. Local queue – Accepted events are stored in SQLite with
   PENDING status.
4. Authentication – A basic access-token check is performed
   before delivery.
5. Delivery simulator – Pending events are delivered when
   connectivity is available. Failed events remain pending.
6. Receiving endpoint – A laptop is represented as the
   intended destination. Actual network transmission is
   outside this prototype.

## Main components

| Component               | File        | Responsibility                               |
| ----------------------- | ----------- | -------------------------------------------- |
| Event model             | events.py   | Defines event structure                      |
| Priority filter         | filter.py   | Selects relevant events                      |
| Local queue             | queue.py    | Stores pending events                        |
| Processing and delivery | delivery.py | Coordinates filtering and simulated delivery |
| Demonstration           | demo.py     | Runs an end-to-end scenario                  |

## Key limitations

- No real RF signal processing.
- No actual 5G or network transmission.
- No machine-learning inference.
- Basic token authentication only.
- No production-grade device identity or encryption.
