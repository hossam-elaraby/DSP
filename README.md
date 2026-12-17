# DSP
## Automated lab verification

Open the GUI **Test** tab and select **All Labs**, **Correlation**, or **FIR Filtering**.

From the project directory:

```sh
python test_runner.py all
python test_runner.py correlation
python test_runner.py fir
python -m pytest tests/test_lab_fixtures.py -q
```

The original supplied fixture archives are extracted into `tasks/Lab 7/Correlation Task Files` and `tasks/Lab 8/FIR test cases`. The FIR suite checks all eight supplied cases, with each filtered ECG checked using both direct and frequency-domain methods (12 checks). It checks lengths, indices, absolute error below 0.01, and odd symmetric coefficients. The correlation suite checks the supplied output and time delay, and independently calculates normalized circular-correlation classification scores for both test signals. The classification instructions do not provide ground-truth labels. Class 1 is down (A); Class 2 is up (B).

Time delay uses the circular peak index divided by Fs, matching the supplied lab convention. The signed shortest-lag interpretation is also exposed through `signed_delay_samples` and `signed_delay_seconds`.
