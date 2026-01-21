# FastAPI Demo – Simple Users API

This is a **simple demo project** built with **FastAPI (Python)** will help you to know:
- What an API is
- What an endpoint means
- How to send requests (get/post)
- How to send JSON data
- How to consume this API from ASP.NET

This project uses **in-memory data** (no database).

---

## 1️⃣ Project Overview

The API manages a simple **Users** collection:

- Get a user by ID
- Get all users
- Add a new user using JSON

⚠️ Data is stored in memory and will be lost when the server stops.

---

## 2️⃣ Project Structure

```text
main.py        # FastAPI application
README.md      # Project documentation
````

---

## 3️⃣ Running the Project

### Requirements

* Python 3.9+
* pip

### Install dependencies

```bash
pip install fastapi uvicorn pydantic
```

### Run the server

```bash
python main.py
```

The API will run on:

```
http://localhost:5000
```

---

## 4️⃣ API Endpoints

### 🔹 Get all users

**GET**

```
/users
```

**Response**

```json
{
  "1": {
    "name": "Ahmad Ashraf",
    "age": 21
  }
}
```

---

### 🔹 Get user by ID

**GET**

```
/user/{user_id}
```

**Example**

```
/user/1
```

**Response**

```json
{
  "name": "Ahmad Ashraf",
  "age": 21
}
```

If the user does not exist:

```json
{
  "error": "User not found"
}
```

---

### 🔹 Add a new user

**POST**

```
/add_user
```

### Request Body (JSON)

```json
{
  "name": "Ali",
  "age": 25
}
```

### Response

```json
{
  "message": "User added successfully",
  "user_id": 2,
  "user": {
    "name": "Ali",
    "age": 25
  }
}
```

---

## 5️⃣ Testing the API (Swagger UI) or Thander Client from VScode extensions  

FastAPI provides automatic API documentation.

Open:

```
http://localhost:5000/docs
```

You can:

* See all endpoints
* Send requests
* Test JSON bodies directly

This is the easiest way to test the API, But We need to test it from ASP or any backend.

---

## 6️⃣ Sending Requests from ASP.NET (Example)
I tried to search how to implements this in ASP .NET and i found this:

### Example: POST request from ASP.NET

### 📁 Controllers/FastApiController.cs

```csharp
using Microsoft.AspNetCore.Mvc;
using System.Text;
using System.Text.Json;

[ApiController]
[Route("api/fastapi")]
public class FastApiController : ControllerBase
{
    private readonly HttpClient _httpClient;

    public FastApiController(HttpClient httpClient)
    {
        _httpClient = httpClient;
    }

    // POST: api/fastapi/add-user
    [HttpPost("add-user")]
    public async Task<IActionResult> AddUser()
    {
        // 1️⃣ Data that will be sent to FastAPI
        var data = new
        {
            name = "Ali",
            age = 25
        };

        // 2️⃣ Serialize to JSON
        var json = JsonSerializer.Serialize(data);
        var content = new StringContent(json, Encoding.UTF8, "application/json");

        // 3️⃣ Call FastAPI endpoint
        var response = await _httpClient.PostAsync(
            "http://localhost:5000/add_user",
            content
        );
        // response here can be any thing after calling (in get request it will be the data you get to complete the controller function)

        // 4️⃣ Read response
        var result = await response.Content.ReadAsStringAsync();

        return Ok(result);
    }
}
```

### 📄 Program.cs

```csharp
builder.Services.AddHttpClient();
```

---

## 7️⃣ Important Notes

* The API **only accepts JSON** for POST requests
* `Content-Type` must be:

```
application/json
```

* `age` must be an integer (not a string)
* This project is for **learning and testing purposes**

---

## 8️⃣ Common Errors

### 422 Unprocessable Entity

This means:

* JSON is missing
* JSON format is invalid
* Required fields are missing

Make sure the request body is valid JSON.
