// Plan B: MakeCode receiver (makecode.microbit.org → JavaScript tab, then switch to Blocks).
// Same job as the MicroPython starter: read one label per line and react.
serial.setBaudRate(BaudRate.BaudRate115200)
serial.onDataReceived(serial.delimiters(Delimiters.NewLine), function () {
    let label = serial.readUntil(serial.delimiters(Delimiters.NewLine))
    if (label == "hand up") {
        basic.showIcon(IconNames.Happy)
    } else if (label == "hand down") {
        basic.showIcon(IconNames.Sad)
    } else if (label == "unsure") {
        basic.showString("?")
    } else {
        basic.clearScreen()
    }
})
