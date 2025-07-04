# Introduction to APIs :

- APIs (Application Programming Interfaces) are a way for different applications to communicate with each other. 
- They allow one application to request services or data from another application, and receive the response in a structured format.

- Public apis on GITHUB : [Public Apis](https://github.com/public-apis/public-apis)


# APIS in Python (youtube) :

- Python requires a package called `requests` to be installed in your device to handle api data
- for that , use command `pip install requests` in your terminal

- Kindly refer to the course instructor `Craige Dennis` from freecodecamp.org 's Yputube channel :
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

