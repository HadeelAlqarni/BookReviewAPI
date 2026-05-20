* Book Review API
This project is a simple Book Review API built using Django REST Framework and JWT Authentication.

The system allows users to:
- Register and login
- Change password
- View books
- Add reviews to books
- Update or delete their own reviews
Admin users can also manage books by creating, updating and deleting them.

--------------------------------------------------------------------------

* Technologies Used:
- Python
- Django
- Django REST Framework
- SimpleJWT

--------------------------------------------------------------------------

How to Run the Project Locally:
1. Open the project folder using PyCharm or any code editor.
2. Install the required packages:
- pip install -r requirements.txt
3. Make migrations:
python manage.py makemigrations
4. Apply migrations:
python manage.py migrate
5. Run the server:
python manage.py runserver
6. Open the browser and go to:
http://127.0.0.1:8000/

--------------------------------------------------------------------------

* How to Test Each Endpoint Using Postman
All endpoints were tested successfully using Postman.

Authentication Endpoints:
1.Register User
Endpoint:
POST /api/register/
This endpoint was tested by sending:
- username
- email
- password
Example request body:
{
   "username": "hadeel",
   "email": "hadeel@gmail.com",
   "password": "hadeelali"
}
The system successfully created a new user account.

2.Login User
Endpoint:
POST /api/token/
This endpoint was tested by sending username and password.
Example request body:
{
   "username": "hadeel",
   "password": "hadeelali"
}
The system returned:
- Access Token
- Refresh Token
The access token was used later for protected endpoints.

3.Refresh Token
Endpoint:
POST /api/token/refresh/
This endpoint was tested after the access token expired.
Example request body:
{
   "refresh": "refresh_token_here"
}
The system generated a new access token successfully.

4.Change Password
Endpoint:
PUT /api/change-password/
This endpoint was tested using Bearer Token authentication.
Example request body:
{
   "old_password": "hadeelali",
   "new_password": "hadeelalqarni"
}
The password was updated successfully after validating the old password.

--------------------------------------------------------------------------

Book Endpoints:
5.Get All Books
Endpoint:
GET /api/books/
This endpoint was tested to retrieve all books from the database.
The system returned a list of books in JSON format.

6.Get Book Details
Endpoint:
GET /api/books/<id>/
Example:
GET /api/books/1/
The system returned the details of the selected book.

7.Create Book
Endpoint:
POST /api/books/create/
This endpoint was tested using an admin account and Bearer Token authentication.
Example request body:
{
   "title": "Atomic Habits",
   "author": "James Clear",
   "description": "Self improvement book"
}
The book was added successfully to the database.

8.Update Book
Endpoint:
PUT /api/books/<id>/update/
Example:
PUT /api/books/1/update/
Example request body:
{
   "title": "Atomic Habits Updated",
   "author": "James Clear",
   "description": "Updated description"
}
The selected book was updated successfully.

9.Delete Book
Endpoint:
DELETE /api/books/<id>/delete/
Example:
DELETE /api/books/1/delete/
This endpoint was tested using an admin account.
The selected book was deleted successfully from the database.

--------------------------------------------------------------------------

Review Endpoints:
10.Create Review
Endpoint:
POST /api/books/<book_id>/reviews/create/
Example:
POST /api/books/2/reviews/create/
Example request body:
{
   "rating": 5,
   "comment": "Amazing book"
}
The review was linked successfully to both the selected book and the authenticated user.

11.Get Reviews
Endpoint:
GET /api/books/<book_id>/reviews/
Example:
GET /api/books/2/reviews/
The system returned all reviews related to the selected book.

12.Update Review
Endpoint:
PUT /api/reviews/<id>/update/
Example:
PUT /api/reviews/1/update/
Example request body:
{
   "rating": 4,
   "comment": "Updated review"
}
The review was updated successfully by its owner.

13.Delete Review
Endpoint:
DELETE /api/reviews/<id>/delete/
Example:
DELETE /api/reviews/1/delete/
The review was deleted successfully by its owner.

--------------------------------------------------------------------------

* Notes
- Only authenticated users can add reviews.
- Users can only edit or delete their own reviews.
- Only admin users can manage books.
- All endpoints were tested successfully using Postman.

--------------------------------------------------------------------------

* Description of Authentication Mechanism Used:
This project uses JWT Authentication implemented using SimpleJWT with Django REST Framework.
When the user logs in using /api/token/ the system generate
- Access Token
- Refresh Token
The Access Token is used to access protected endpoints such as:
- Change password
- Add review
- Update review
- Delete review
The token is added in Postman using:
Authorization → Bearer Token
If the access token expires a new access token can be generated using:
/api/token/refresh/
Permissions were also implemented to protect the endpoints and control user access.

--------------------------------------------------------------------------

* Developer
This project was developed by Hadeel Alqarni as part of my final project for learning Django REST Framework and API development.
Thanks for everything, Miss Hosnia <3
