## Assignment
- Please use our `Receipt OCR API` and `PDF-to-JPEG Convert API` to perform OCR processing on multi-pages PDF document and display the obtained result on screen.
- `Receipt OCR API` only accepts JPEG input so you will need to use `PDF-to-JPEG Convert API` to convert PDF document to JPEG images.
- You can find API references and Auth token in `References` folder.
- The API endpoints are as follows
```
## PDF-to-JPEG Convert API
https://api-gt01-sandbox.fastaccounting.jp/fa/v1.5/convert_to_jpg

## Receipt OCR API
https://api-gt01-sandbox.fastaccounting.jp/fa/v1.5/receipt
```

### Implementation Environment
- Development Languages：Python
- For middlewares such as Database, Web Server you can use whatever you like.

### Notes on assignment evaluation
- Minimal front-end implementation is totally fine.
- Please store the history of OCR result in the DB and display them on the screen.
- Please write unit tests if possible (not required, but this would be a plus point).
- For evaluation, we will look at code readability, extensibility, maintainability, etc.
- While we will also evaluate the design philosophy regarding overall structure, scalability, and maintainability, please aim for a scope that can be implemented within approximately 5-8 hours.


### Submission of Assignments
- Once completed, please Zip the file and submit it at the following URL.
　→ https://app.box.com/f/5e4426daf6f34513bd898cec738e72e8 

- Please include your name in the file name.
- Please do not publish the assignment and deliverables on Github.

- Please contact our recruiter or your agency representative after submitting your work.
- Please note that it may take up to a week for us to evaluate your proposal.



### Notes

  sqlite3 app.db ".tables"                                                                                                             
  sqlite3 app.db ".schema upload"


  rm app.db                                                                                                   
  uvicorn app.main:app --reload
