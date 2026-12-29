Human Heart Rate Analysis Using Python

1.Project Overview

This project explores the use of Python for analysing and visualising human heart rate data.

The objective is to develop a simple computational tool that processes heart rate measurements, calculates statistical summaries and displays variations in heart rate over time.

2. Project Objectives

- Calculate the average heart rate from sample measurements.
- Identify the minimum and maximum heart rate values.
- Calculate the standard deviation to assess heart rate variability.
- Analyse variations in heart rate measurements.
- Visualise heart rate data using Python graphs.
- Apply basic statistical analysis techniques in a biomedical engineering context.
- Develop practical Python programming skills for biomedical data analysis.

3. Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib

4. Methodology

The project used a manually defined sample dataset containing eight heart rate measurements, expressed in beats per minute (BPM).

Python was used to process and analyse the dataset through the following steps:

1. **Data Definition:** Created a list containing eight sample heart rate measurements.
2. **Statistical Analysis:** Used NumPy to calculate the average, minimum and maximum heart rates.
3. **Variability Analysis:** Calculated the standard deviation to examine the spread of the measurements around the mean.
4. **Data Visualisation:** Used Matplotlib to generate a line graph illustrating changes across the eight measurements.
5. **Results Interpretation:** Examined the calculated statistics and visualisation to describe the characteristics of the sample dataset.

The dataset consists of illustrative values rather than measurements collected from actual participants. Therefore, the analysis is intended for educational purposes and does not provide a clinical assessment.

5. Expected Outcomes

The program is expected to produce:

- Average heart rate.
- Minimum heart rate.
- Maximum heart rate.
- A graph showing changes in heart rate measurements.

 6. Project Status

Currently in development.

7. Disclaimer

This project is intended for educational and computational learning purposes only. It is not designed for medical diagnosis or clinical decision-making.

 8. Results and Visualisation

The analysis of the eight sample heart rate measurements produced the following statistical results:

| Statistical Measure | Result |
|---|---:|
| Average Heart Rate | 77.00 BPM |
| Maximum Heart Rate | 82 BPM |
| Minimum Heart Rate | 72 BPM |
| Standard Deviation | 3.12 BPM |

 Data Interpretation

The calculated average heart rate was 77 BPM. The measurements ranged from 72 BPM to 82 BPM, with a standard deviation of approximately 3.12 BPM.

This indicates that the sample measurements were relatively closely grouped around the average value.

Graphical Representation

The following graph illustrates the variation in the sample heart rate measurements.

![Heart Rate Analysis](heart_rate_graph.png)

 9. Project Limitations

Although this project demonstrates basic statistical analysis and visualisation of heart rate data, several limitations should be considered:

- **Limited Dataset:** The analysis uses only eight sample measurements, which limits the conclusions that can be drawn.
- **Illustrative Data:** The measurements were manually defined for educational purposes and were not obtained from actual participants.
- **Limited Variables:** Factors such as age, physical activity, health status and measurement conditions were not considered.
- **Basic Statistical Analysis:** The project focuses on descriptive statistics and does not include advanced statistical modelling or clinical interpretation.

Future improvements could include using a larger dataset, incorporating additional physiological variables and exploring more advanced biomedical data analysis techniques.
