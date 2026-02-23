I used FastAPI’s interactive Swagger UI for functional testing, curl for endpoint validation, and verified generated PDFs and database records manually.

--------------- INSTRUCTIONS ---------------

pip install -r requirements.txt
python -m app.init_db
python -m data.seed
python -m uvicorn app.main:app --reload

ATT: Use any DB extension to view the .db

After completing the above instructions, go to the URL provided and try out: http://generatedIP/docs

--------------- Test request certificate ( browser ) ---------------

Click POST /certificate/request

Click Try it out

Enter a national_id
(copy one from your seeded DB)

Click Execute ( similar procedure for the GET )

Response:

    status (NO_RECORD or HAS_RECORD)

    verification code

    PDF path

--------------- Examples enpoints for CURL or POSTMAN ---------------

POST: "http://generatedIP/certificate/request?national_id=123-45-6789"
GET: "http://generatedIP/certificate/verify/PASTE_VERIFICATION_CODE_HERE"