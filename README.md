<!-- @format -->

# EdgeLink – Resilient Edge Data Gateway

## Overview

EdgeLink is a small Python prototype exploring how an edge gateway can reduce unnecessary data transmission and handle temporary network interruptions.

The prototype uses synthetic events rather than real RF data. It filters events by priority, stores selected events locally using SQLite, and simulates delivery when connectivity returns.

The aim is to demonstrate a simple, practical approach to data selection and resilience in an edge environment.

## Problem Being Explored

The Rowden scenario identifies unnecessary data transmission and poor connectivity as two engineering challenges.

EdgeLink explores a simple approach to both:

- Filter out low-priority events before transmission.
- Store relevant events locally while offline.
- Deliver pending events when connectivity returns.
- Check a basic access token before delivery.

## Architecture

The prototype follows a straightforward processing flow:

1. Synthetic events are created.
2. The priority filter evaluates incoming events.
3. Accepted events are stored in a local SQLite queue.
4. The delivery simulator checks the access token.
5. Pending events are delivered when connectivity is available.

See [ARCHITECTURE.md](ARCHITECTURE.md) for the component breakdown, architecture flow, assumptions and known limitations.

## Technology

- **Python 3.13** – application logic
- **SQLite** – local event queue and persistence
- **pytest** – automated testing

## Project Structure

```text
edgelink/
├── demo.py
├── src/
│   └── edgelink/
│       ├── __init__.py
│       ├── events.py
│       ├── filter.py
│       ├── queue.py
│       ├── delivery.py
│       └── demo.py
├── tests/
│   ├── test_delivery.py
│   ├── test_filter.py
│   ├── test_processor.py
│   └── test_queue.py
├── ARCHITECTURE.md
├── README.md
└── requirements.txt
```

## Setup

### 1. Create a virtual environment

From the project root, run:

```bash
python -m venv .venv
```

### 2. Activate the virtual environment

On Windows:

```cmd
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Demonstration

From the project root, run:

```bash
python -m src.edgelink.demo
```

Alternatively, use the root-level wrapper:

```bash
python demo.py
```

The demonstration:

1. Creates three synthetic events with LOW, MEDIUM and HIGH priorities.
2. Filters out the low-priority event.
3. Queues the medium- and high-priority events.
4. Simulates a network outage, keeping pending events in the local queue.
5. Simulates connectivity recovery and delivery of pending events.

The demonstration database is reset at the beginning of each run to make repeated demonstrations consistent.

## Run Tests

Run the automated test suite:

```bash
python -m pytest -v
```

The current test suite contains **17 automated tests** covering:

- Event creation and priority handling.
- Priority filtering.
- Event processing and duplicate prevention.
- Local queue storage.
- Offline behaviour and pending events.
- Delivery after connectivity recovery.
- Failed delivery handling.
- Basic access-token validation.

**Test result: 17 passed.**

## Assumptions and Limitations

This is a software simulation and prototype, not a complete field-deployable system.

The following assumptions and limitations apply:

- Events are synthetic; no SDR or RF hardware is connected.
- Network connectivity and delivery are simulated.
- No actual 5G transmission takes place.
- The priority filter uses fixed rules rather than a machine-learning model.
- Authentication uses a demonstration token.
- Production security, encryption, device identity and deployment resilience would require further engineering.

These limitations keep the prototype focused on demonstrating data selection and intermittent connectivity without introducing unnecessary hardware or infrastructure dependencies.

## Future Improvements

1. Evaluate lightweight inference approaches for edge hardware to explore more intelligent event selection.
2. Implement secure device authentication and encrypted communication with a real receiving endpoint.

## AI Assistance

AI tools were used to support parts of the development and review process. The implementation, design decisions and test results were reviewed and checked as part of the development process.
