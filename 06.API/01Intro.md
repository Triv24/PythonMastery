# Introduction to APIs :

- APIs (Application Programming Interfaces) are a way for different applications to communicate with each other. 
- They allow one application to request services or data from another application, and receive the response in a structured format.

- Public apis on GITHUB : [Public Apis](https://github.com/public-apis/public-apis)


# APIS in Python (youtube) :

- Python requires a package called `requests` to be installed in your device to handle api data
- for that, use the command `pip install requests` in your terminal

- Kindly refer to the course instructor `Craige Dennis` from freecodecamp.org 's Youtube channel :
    - [Python API Tutorial](https://youtu.be/WXsD0ZgxjRw?si=AeNbac5Gx351WsvP)

## Types of APIs :

1. Web-based API
2. Remote API
3. Local API
4. REST API
5. SOAP API

### RESTful API :
- Basically, REST stands for `Representational State Transfer`.
- When APIs embrace the style and constraints of REST, they are said to be RESTful APIs.

### How the Web works :
- Web Client -> Browser
- By entering an URL (Universal Resource Locator) in the browser, we connect it to a server.

- There is a scheme in the URL -- HTTP
- HTTP is a protocol that allows the client and server to communicate with each other.
- A specific word/requests make them do a specific task :
    - GET : Retrieve data
    - POST : Send data
    - PUT : Update data
    - DELETE : Delete data
    - PATCH : Partially update data
    - HEAD : Retrieve headers
    - OPTIONS : Retrieve available methods, etc.....

- HTTP is a 'stateless' protocol - which means that once the request recieves a response, it's all done!

- another way to pass information around is through `headers` and `query parameters`
- `headers` are used to pass information about the request itself, like the type of data being sent, or the type of data being expected in the response. 
    - one of the important ones is the `status code`.
- `query parameters` are used to pass information about the data being requested, like the id of the data being requested.

#### Lets take a look at how the restful approach takes advantage of the web and its tooling for your benefit :

![Guiding Architectural constraints]({9AD48D66-6488-47D7-B23B-50668FCE46DE}.png)

> `JSON` : JavaScript Object Notation

- Whatever we want to do to the resousces pcan be expressed through an acronym `CRUD` :
- `C` : Create
- `R` : Read 
- `U` : Update
- `D` : Delete

- Explore an API online. Try to understand the structure of the API, the methods it uses, and the data it returns.
- Try to make a request to the API using a tool like Postman or cURL.
- Try to understand the response from the API, and how it relates to the request you made.

### One more thing to explore about API - Status Codes :
- Status codes are used to indicate the outcome of a request.
- They are usually 3-digit numbers, and they can be categorized into five groups:
    - 1xx : Informational
    - 2xx : Success
    - 3xx : Redirection
    - 4xx : Client Error
    - 5xx : Server Error
   
- Here are some common status codes :
    - 200 : OK
    - 201 : Created
    - 202 : Accepted
    - 204 : No Content
    - 400 : Bad Request
    - 401 : Unauthorized
    - 403 : Forbidden
    - 404 : Not Found
    - 500 : Internal Server Error

- For example, a 200 status code means the request was successful, while a 404 status code means the requested resource was not found.


### The `curl` command :
- `Curl` is an Open Source Tool that is used to send data back and forth and it runs locally on your computer.
- `curl` is a command-line tool that allows you to send HTTP requests and view HTTP responses
- to install `curl` on your computer, you can use the following command :
    - `sudo apt-get install curl` (for Ubuntu)
    - `brew install curl` (for Mac)
    - `pip install requests` (for Python)

- Here are some common `curl` commands :
    - `curl -X GET http://example.com` : Send a GET request to the specified
    - `curl -X POST http://example.com` : Send a POST request to the specified
    - `curl -X PUT http://example.com` : Send a PUT request to the specified
    - `curl -X DELETE http://example.com` : Send a DELETE request to the specified
    - `curl -X GET http://example.com -H "Authorization: Bearer YOUR_TOKEN"` : Send a GET request to the specified with a Bearer token

 - `curl -X POST http://example.com -H "Content-Type: application/json"` : Send a POST request to the specified with a JSON body
- Kindly refer to the course instructor `Craige Dennis` from freecodecamp.org 's Youtube channel :
    - [Python API Tutorial](https://youtu.be/WXsD0ZgxjRw?si=AeNbac5Gx351WsvP)

## Types of APIs :

1. Web-based API
2. Remote API
3. Local API
4. REST API
5. SOAP API

### RESTful API :
- Basically, REST stands for `Representational State Transfer`.
- When APIs embrace the style and constraints of REST, they are said to be RESTful APIs.

### How the Web works :
- Web Client -> Browser
- By entering an URL (Universal Resource Locator) in the browser, we connect it to a server.

- There is a scheme in the URL -- HTTP
- HTTP is a protocol that allows the client and server to communicate with each other.
- A specific word/requests make them do a specific task :
    - GET : Retrieve data
    - POST : Send data
    - PUT : Update data
    - DELETE : Delete data
    - PATCH : Partially update data
    - HEAD : Retrieve headers
    - OPTIONS : Retrieve available methods, etc.....

- HTTP is a 'stateless' protocol - which means that once the request recieves a response, it's all done!

- another way to pass information around is through `headers` and `query parameters`
- `headers` are used to pass information about the request itself, like the type of data being sent, or the type of data being expected in the response. 
    - one of the important ones is the `status code`.
- `query parameters` are used to pass information about the data being requested, like the id of the data being requested.

#### Lets take a look at how the restful approach takes advantage of the web and its tooling for your benefit :

![Guiding Architectural constraints]({9AD48D66-6488-47D7-B23B-50668FCE46DE}.png)

> `JSON` : JavaScript Object Notation

- Whatever we want to do to the resousces pcan be expressed through an acronym `CRUD` :
- `C` : Create
- `R` : Read 
- `U` : Update
- `D` : Delete

- Explore an API online. Try to understand the structure of the API, the methods it uses, and the data it returns.
- Try to make a request to the API using a tool like Postman or cURL.
- Try to understand the response from the API, and how it relates to the request you made.

### One more thing to explore about API - Status Codes :
- Status codes are used to indicate the outcome of a request.
- They are usually 3-digit numbers, and they can be categorized into five groups:
    - 1xx : Informational
    - 2xx : Success
    - 3xx : Redirection
    - 4xx : Client Error
    - 5xx : Server Error
   
- Here are some common status codes :
    - 200 : OK
    - 201 : Created
    - 202 : Accepted
    - 204 : No Content
    - 400 : Bad Request
    - 401 : Unauthorized
    - 403 : Forbidden
    - 404 : Not Found
    - 500 : Internal Server Error

- For example, a 200 status code means the request was successful, while a 404 status code means the requested resource was not found.


### The `curl` command :
- `Curl` is an Open Source Tool that is used to send data back and forth and it runs locally on your computer.
- `curl` is a command-line tool that allows you to send HTTP requests and view HTTP responses
- to install `curl` on your computer, you can use the following command :
    - `sudo apt-get install curl` (for Ubuntu)
    - `brew install curl` (for Mac)
    - `pip install requests` (for Python)

- Here are some common `curl` commands :
    - `curl -X GET http://example.com` : Send a GET request to the specified
    - `curl -X POST http://example.com` : Send a POST request to the specified
    - `curl -X PUT http://example.com` : Send a PUT request to the specified
    - `curl -X DELETE http://example.com` : Send a DELETE request to the specified
    - `curl -X GET http://example.com -H "Authorization: Bearer YOUR_TOKEN"` : Send a GET request to the specified with a Bearer token

 - `curl -X POST http://example.com -H "Content-Type: application/json"` : Send a POST request to the specified with a JSON body

