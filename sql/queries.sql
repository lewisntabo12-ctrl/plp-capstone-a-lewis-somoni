
-- 1. Monthly revenue performance
SELECT
    Month,
    ROUND(Revenue, 2) AS Revenue,
    Orders,
    Units_Sold
FROM monthly_summary
ORDER BY Month;


-- 2. Top 10 products by revenue
SELECT
    StockCode,
    Description,
    SUM(Quantity) AS Units_Sold,
    ROUND(SUM(LineValue), 2) AS Revenue
FROM sales
GROUP BY StockCode, Description
HAVING SUM(LineValue) > 0
ORDER BY Revenue DESC
LIMIT 10;


-- 3. Countries contributing the most revenue
SELECT
    Country,
    ROUND(Revenue, 2) AS Revenue,
    Orders,
    Units_Sold
FROM country_summary
ORDER BY Revenue DESC
LIMIT 10;


-- 4. Customer value analysis using JOIN
SELECT
    c.CustomerID,
    c.Segment,
    c.Recency,
    c.Frequency,
    ROUND(c.Monetary, 2) AS Customer_Spend,
    COUNT(DISTINCT s.InvoiceNo) AS Verified_Orders
FROM customer_rfm AS c
JOIN sales AS s
    ON c.CustomerID = s.CustomerID
GROUP BY
    c.CustomerID, c.Segment, c.Recency,
    c.Frequency, c.Monetary
ORDER BY Customer_Spend DESC
LIMIT 20;


-- 5. Customer segments by size and spending
SELECT
    Segment,
    COUNT(*) AS Customer_Count,
    ROUND(AVG(Monetary), 2) AS Average_Spend,
    ROUND(SUM(Monetary), 2) AS Total_Spend
FROM customer_rfm
GROUP BY Segment
HAVING COUNT(*) >= 10
ORDER BY Total_Spend DESC;


-- 6. Rank countries by revenue using a window function
SELECT
    Country,
    ROUND(Revenue, 2) AS Revenue,
    RANK() OVER (ORDER BY Revenue DESC) AS Revenue_Rank
FROM country_summary
ORDER BY Revenue_Rank;
