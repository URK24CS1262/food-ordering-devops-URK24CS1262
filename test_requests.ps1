Invoke-RestMethod http://127.0.0.1:5000/health
Invoke-RestMethod http://127.0.0.1:5000/api/restaurants
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:5000/api/users -ContentType "application/json" -Body '{"name":"Asha","email":"asha@example.com"}'
Invoke-RestMethod http://127.0.0.1:5000/api/users
Invoke-RestMethod http://127.0.0.1:5001/
