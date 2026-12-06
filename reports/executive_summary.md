
# Executive Summary
## Online Retail Sales Performance and Customer Value Analytics

**Prepared for:** Commercial and Operations Manager  
**Dataset:** UCI Online Retail Dataset  
**Reporting period:** 01 December 2010 – 09 December 2011  
**Currency:** British Pounds (£)

### 1. Business Problem

Retail businesses need to understand which products, markets and customer
groups contribute most to sales. Without this information, decisions about
product prioritisation, customer retention and commercial planning may be
based on assumptions rather than evidence.

This project analyses historical online retail transactions to identify
revenue patterns, high-performing products and countries, valuable customer
segments, and differences in transaction values between weekdays and
weekends.

### 2. Key Performance Findings

The analysis identified the following headline results:

- **Total revenue:** £10,631,048.74
- **Total orders:** 19,959
- **Units sold:** 5,572,419
- **Identified customers:** 4,338
- **Average order value:** £532.64

**Product performance:** The leading product by revenue was
DOTCOM POSTAGE (StockCode: DOT),
generating £206,248.77.

**Geographic performance:** United Kingdom was the highest
revenue-contributing country, generating £8,990,682.03.

**Time performance:** 2011-11 was the strongest month,
with revenue of £1,503,866.78.

### 3. Customer Value Analysis

RFM segmentation identified five customer groups based on recency,
purchase frequency and monetary value.

- **Champions:** 929 customers, contributing
  70.1% of identified customer spend.
- **At Risk:** 1,556 customers, representing
  35.9% of identified customers.
- Champions represented 21.4% of identified
  customers.

The results indicate that a relatively small group of highly valuable
customers contributes a substantial share of customer spending. At the
same time, the sizeable At Risk segment creates an opportunity for targeted
customer re-engagement.

### 4. Weekday vs Weekend Analysis

Transaction-level analysis compared 17,755 weekday
transactions with 2,204 weekend transactions.

- **Weekday average transaction value:** £553.32
- **Weekend average transaction value:** £366.06
- **Mann–Whitney U test p-value:** 2.5341 × 10⁻⁹

At the 5% significance level, the null hypothesis was rejected. The test
provides evidence of a statistically significant difference in transaction
value distributions between weekdays and weekends. Weekday transactions
also had a higher observed average value.

This finding does not establish that the day of the week causes the
difference, but it can inform further investigation of purchasing patterns.

### 5. Business Recommendations

1. **Protect high-value customers:** Develop loyalty initiatives,
   personalised communication and retention offers for Champions.

2. **Re-engage At Risk customers:** Use targeted campaigns and relevant
   product recommendations to encourage repeat purchases.

3. **Prioritise leading products:** Monitor stock availability and
   purchasing trends for high-revenue products while evaluating their
   longer-term performance.

4. **Strengthen leading markets:** Investigate what drives revenue in the
   highest-performing countries before allocating additional marketing
   resources.

5. **Review weekday and weekend strategy:** Investigate differences in
   customer behaviour and test targeted promotions rather than assuming
   that higher weekday transaction values automatically justify a change
   in operating schedules.

### 6. Expected Business Impact

Implementing these recommendations could help the business improve
customer retention, focus commercial resources on valuable customers and
products, and make more evidence-based marketing and operational decisions.

The analysis provides a historical baseline against which future sales
performance and campaign outcomes can be evaluated.

### 7. Limitations

- The dataset represents historical transactions from a UK-based online
  retailer and may not represent current retail conditions or other markets.
- The dataset contains no operating costs, so revenue must not be interpreted
  as profit.
- Some transactions have missing customer identifiers, limiting customer
  segmentation to records with identifiable customers.
- RFM segments are analytical classifications based on this dataset and
  should not be treated as permanent customer characteristics.
- Statistical significance does not establish causation.
- The analysis describes historical performance and is not a forecast.

### Conclusion

The analysis demonstrates how transaction data can support commercial
decision-making. By combining data cleaning, exploratory analysis, SQL,
customer segmentation and statistical testing, the project identifies
actionable opportunities in customer retention, product prioritisation
and market performance.
