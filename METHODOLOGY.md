# A/B Testing Methodology

## Objective
To compare the performance of two machine learning model variants (Model A and Model B) using live request traffic.

## Hypothesis
Model A and Model B may differ in latency and prediction behavior.  
We test whether the latency difference between the two models is statistically significant.

## Traffic Splitting
Incoming requests are randomly assigned:
- 50% to Model A
- 50% to Model B

## Logged Metrics
For each request, the system logs:
- Request ID
- Timestamp
- Model variant used
- Input features
- Prediction result
- Latency (ms)

## Evaluation Metrics
Primary metric:
- Mean prediction latency

Secondary metric:
- Mean prediction output

## Statistical Test
We use an **independent two-sample t-test** to compare latency between the two models.

### Significance rule
- p-value < 0.05 → statistically significant difference
- p-value ≥ 0.05 → no significant difference

## Decision Criteria
If latency difference is statistically significant:
- Choose the faster model

Otherwise:
- No clear winner
- More data required
