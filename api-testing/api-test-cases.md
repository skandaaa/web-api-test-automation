# API Testing Documentation

## Project: JSONPlaceholder API Testing

**Tool:** Postman  
**Base URL:** https://jsonplaceholder.typicode.com

| ID | Scenario | Method | Endpoint | Expected status | Observed result |
|---|---|---|---|---|---|
| API-01 | Retrieve Post 1 | GET | `/posts/1` | 200 OK | Successful response received |
| API-02 | Create a post | POST | `/posts` | 201 Created | Successful response received; returned ID was 101 |
| API-03 | Update Post 1 | PUT | `/posts/1` | 200 OK | 2/2 Postman tests passed |
| API-04 | Delete Post 1 | DELETE | `/posts/1` | 200 OK | 2/2 Postman tests passed |

## API-01: GET – Retrieve Post 1
**Request:** `GET /posts/1`

**Validations:** status 200; response contains `userId`, `id`, `title`, and `body`; response time below 2000 ms.

**Observed:** Post details were returned successfully.

## API-02: POST – Create Post
**Request:** `POST /posts`

**Request body:**
```json
{
  "title": "QA Automation Test",
  "body": "Created using Postman API testing",
  "userId": 1
}
```

**Validations:** status 201; response values match the submitted title, body, and userId; response contains an ID.

**Observed:** Response returned the submitted values and ID `101`.

## API-03: PUT – Update Post 1
**Request:** `PUT /posts/1`

**Request body:**
```json
{
  "id": 1,
  "title": "Updated QA Automation Test",
  "body": "Updated using Postman API testing",
  "userId": 1
}
```

**Validations:** status 200; response ID, title, body, and userId match the updated values.

**Observed:** `200 OK`; 2/2 Postman tests passed.

## API-04: DELETE – Delete Post 1
**Request:** `DELETE /posts/1`

**Request body:** None.

**Validations:** status 200; response body is an empty JSON object `{}`.

**Observed:** `200 OK`; 2/2 Postman tests passed.

## Summary
Four API operations were exercised: GET, POST, PUT, and DELETE. PUT and DELETE each showed 2/2 Postman assertions passing. GET and POST responses were observed successfully; their test-result counts were not captured in the screenshots.

**Note:** JSONPlaceholder is a demo REST API. POST, PUT, and DELETE return simulated responses; changes are not permanently saved on the server.
