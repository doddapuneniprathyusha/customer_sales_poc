```mermaid
erDiagram
 
CUSTOMER {
    int CustomerID PK
    string Name
    string City
}
 
PRODUCT {
    int ProductID PK
    string ProductName
    string Category
    float Price
}
 
SALES {
    int SalesID PK
    int CustomerID FK
    int ProductID FK
    int Quantity
}
 
STORES {
    int StoreID PK
    string StoreName
    string City
}
 
SALES }o--|| CUSTOMER : "belongs to"
SALES }o--|| PRODUCT : "contains"
SALES }o--|| STORES : "sold at"
```