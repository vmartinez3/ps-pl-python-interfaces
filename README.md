# PS-PL Python Interface

Python interface for controlling and communicating with FPGA Programmable Logic (PL) from the Processing System (PS).

## 1. Objective

This project provides a modular Python framework for interacting with FPGA hardware resources implemented in the PL.

It demonstrates three types of PS-PL interfaces:

- **GPIO:** Digital input/output control.
- **RAM:** Memory read/write operations for signal data transfer.
- **AXI peripherals:** Register-level configuration and status monitoring through custom AXI memory-mapped slave interfaces.

The architecture separates hardware descriptions, communication adapters and high-level hardware operations, allowing the same software functionality to be tested both with simulated hardware and on the actual FPGA target.

## 2. Project Structure

```text
src/
├── interfaces/
│   ├── address_map.py
│   ├── description.py
│   ├── ports.py
│   ├── axi_gpio_adapter.py
│   └── axi_mm_adapter.py
│
├── modules/
│   ├── alarm.py
│   ├── axi_registers.py
│   ├── hardware.py
│   └── ps_pl_unit_controllers/
│       ├── unit_controller_base.py
│       ├── processingControl.py
│       ├── signalConfig.py
│       └── ramOperations.py
│
└── utils/
    ├── bit_functions.py
    └── signal_functions.py

test/
├── host/
├── mock/
└── target/
```

## Main components

| Component | Responsibility |
|---|---|
| `interfaces` | Hardware descriptions and communication adapters |
| `modules` | Hardware operations and peripheral controllers |
| `utils` | Common signal and bit manipulation functions |
| `test/host` | Hardware-independent testing |
| `test/mock` | Mock hardware implementations |
| `test/target` | FPGA hardware integration testing |

## 3. Hardware Interfaces

The hardware address map is centralized in `interfaces/address_map.py`.

Custom AXI peripherals define their register maps and control methods in their respective controllers.

The main hardware resources demonstrated are:

- **Processing control:** Aurora channel status and NCO readiness.
- **Signal configuration:** AWGN scaling and attenuation.
- **RAM:** Signal data transfer between PS and PL.
- **GPIO:** Alarm signaling through digital output.

## 4. Testing

The project uses `pytest` and provides two testing environments.

### Host testing

Uses mock adapters to validate software functionality without FPGA hardware.

```bash
pytest -v test/host/
```

### Target testing

Uses real hardware adapters to validate communication with the FPGA.

```bash
pytest -v test/target/
```

Target tests require a loaded FPGA bitstream implementing the expected interfaces, address map and register definitions.

Both test environments follow the same general organization, allowing software functionality to be validated independently before hardware integration.

**GRADIANT — PS-PL Interface Demonstration**

