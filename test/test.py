import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles

@cocotb.test()
async def test_reset(dut):
    """Test that reset works and UART TX idles high."""
    dut._log.info("Start reset test")

    clock = Clock(dut.clk, 40, units="ns")  # 25MHz
    cocotb.start_soon(clock.start())

    # Reset
    dut.ena.value = 1
    dut.rst_n.value = 0
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    await ClockCycles(dut.clk, 50)

    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 10)

    # UART TX (uo_out[0]) should idle high after reset
    assert dut.uo_out.value[7] == 1, f"UART TX should be high after reset, got {dut.uo_out.value}"
    dut._log.info("Reset test passed")
