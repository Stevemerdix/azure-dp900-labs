SELECT p.Name AS Product, c.Name AS Category, p.ListPrice
FROM SalesLT.Product AS p
JOIN SalesLT.ProductCategory AS c
  ON p.ProductCategoryID = c.ProductCategoryID
ORDER BY p.ListPrice DESC;