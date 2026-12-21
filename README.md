# AI → micro:bit Bridge

A single web page that runs a student's Teachable Machine model (image, pose or sound) in Chrome and sends the winning class name down the USB cable to a micro:bit, one line at a time (for example `hand up`).

Files:
- `index.html`: the bridge page. Everything is in this one file.
- `microbit_starter.py`: the MicroPython starter. Students edit only the `if/elif/else` part.
- `makecode_plan_b.js`: Plan B receiver in MakeCode, if MicroPython serial gives trouble.

## 1. Put it online (once, about 5 minutes)

The camera and USB only work on an `https://` page, so host it on GitHub Pages:

1. On GitHub, create a new public repository, for example `ai-bridge`.
2. Upload `index.html` (Add file → Upload files → Commit).
3. Settings → Pages → Source: **Deploy from a branch**, branch **main**, folder **/ (root)** → Save.
4. After a minute the page is live at `https://<your-username>.github.io/ai-bridge/`. Put that link in OneNote or on the board.

## 2. Test it yourself before Week 4 (about 15 minutes)

Do these in order. Each one checks something I couldn't test without the hardware.

1. **Model loads.** Train any image model in Teachable Machine, then Export Model → Tensorflow.js tab → **Upload my model** → copy the link. Paste it into the bridge and click **Start**. Allow the camera. The bars should move.
2. **Test mode.** With no micro:bit plugged in, the big label should change when you change the class, and the "Sent so far" log should show lines like `would send  hand up\n`.
3. **Flash the starter.** Open python.microbit.org, paste `microbit_starter.py`, change the label names to your classes, and Send to micro:bit.
4. **Free the USB connection.** In the Python editor, disconnect the board (or close that tab). Only one page can use the micro:bit's USB connection at a time. This is the step students will forget.
5. **Connect.** On the bridge page, click **Connect micro:bit** and pick the board from Chrome's list. The badge should turn green. Raise your hand: the board should react within about half a second.
6. **Sound and pose.** Repeat step 1 with a sound model and a pose model. A sound model should show "Listening…"; a pose model should draw the stick figure.

If step 5 connects but the board doesn't react, try Plan B: flash `makecode_plan_b.js` from makecode.microbit.org (JavaScript tab, paste, then Download) and test again. If that works, the problem is MicroPython reading the USB connection while it's running, and Day 18 should use MakeCode blocks.

## 3. How students use it (Day 18)

1. Flash the starter with their own label names, then disconnect the Python editor.
2. Open the bridge, paste their model link, click **Start**.
3. Click **Connect micro:bit** and choose it from the list.
4. Tune the two settings, which are both ideas from Week 2:
   - **Confidence cutoff** (default 80%): below it, the page sends `unsure` instead of a class.
   - **Hold time** (default 500 ms): the answer has to stay the same this long before it's sent. This stops flicker.

Labels are sent in lowercase with spaces kept, exactly as the class names were typed in Teachable Machine. `Hand Up` becomes `hand up`. A label is only sent when it changes; **Send again** resends the current one (useful after a board reset).

## Troubleshooting (this can be the Day 18 slide)

| What you see | Fix |
|---|---|
| The board ignores everything | The label in your `if` doesn't match exactly. Compare it with the big label on the bridge page: lowercase, same spaces. |
| "The micro:bit is busy" | The Python editor still has the USB connection. Disconnect it or close that tab, then Connect again. |
| No micro:bit in Chrome's list | Try another cable (some are charge-only) or another USB port. |
| Camera or microphone blocked | Click the icon in Chrome's address bar → Allow, then Start again. |
| "Couldn't find that model" | In Teachable Machine: Export Model → Upload my model, then copy the link again. |
| It works, then stops | The tab went to the background or the laptop went to sleep. Keep the bridge tab in front. |

## Notes

- Chrome or Edge on a laptop only (Web Serial). Safari and Firefox can run test mode but can't connect to a micro:bit.
- The page loads the same Teachable Machine libraries that Teachable Machine's own export code uses (TensorFlow.js 1.3.1, @teachablemachine/image 0.8, @teachablemachine/pose 0.8, speech-commands 0.4.0) from cdn.jsdelivr.net, so the school network must allow that site.
- Training data never leaves the laptop. The trained model is only online because the student chose Upload my model to get a link.
- Not built yet: the Bluetooth option and the radio relay to other boards (ceiling extension). The relay is plain micro:bit radio code on the receiving board and doesn't need the page to change.
