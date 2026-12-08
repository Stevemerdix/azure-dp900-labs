SELECT Color, COUNT(*) AS ProductCount, AVG(ListPrice) AS AvgPrice
FROM SalesLT.Product
WHERE Color IS NOT NULL
GROUP BY Color
ORDER BY ProductCount DESC;