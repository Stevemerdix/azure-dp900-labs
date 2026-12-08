SELECT ProductID, Name, Color, ListPrice
FROM SalesLT.Product
WHERE Color = 'Black' AND ListPrice > 1000
ORDER BY ListPrice DESC;