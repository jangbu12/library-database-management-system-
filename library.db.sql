BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "Authors" (
	"author_id"	INTEGER,
	"first_name"	VARCHAR(50) NOT NULL,
	"last_name"	VARCHAR(50) NOT NULL,
	"nationality"	VARCHAR(50),
	PRIMARY KEY("author_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "Books" (
	"book_id"	INTEGER,
	"author_id"	INTEGER NOT NULL,
	"isbn"	VARCHAR(20) NOT NULL UNIQUE,
	"title"	VARCHAR(200) NOT NULL,
	"category"	VARCHAR(100) NOT NULL,
	"publisher"	VARCHAR(150) NOT NULL,
	"publication_year"	INTEGER NOT NULL,
	"total_copies"	INTEGER NOT NULL DEFAULT 1,
	"shelf_location"	VARCHAR(30) NOT NULL,
	PRIMARY KEY("book_id" AUTOINCREMENT),
	FOREIGN KEY("author_id") REFERENCES "Authors"("author_id"),
	CHECK("total_copies" >= 0)
);
CREATE TABLE IF NOT EXISTS "Fines" (
	"fine_id"	INTEGER,
	"loan_id"	INTEGER NOT NULL UNIQUE,
	"fine_amount"	DECIMAL(8, 2) NOT NULL,
	"fine_date"	DATE NOT NULL,
	"payment_date"	DATE,
	PRIMARY KEY("fine_id" AUTOINCREMENT),
	FOREIGN KEY("loan_id") REFERENCES "Loans"("loan_id"),
	CHECK("fine_amount" >= 0),
	CHECK("payment_date" IS NULL OR "payment_date" >= "fine_date")
);
CREATE TABLE IF NOT EXISTS "Loans" (
	"loan_id"	INTEGER,
	"student_id"	INTEGER NOT NULL,
	"book_id"	INTEGER NOT NULL,
	"borrow_date"	DATE NOT NULL,
	"due_date"	DATE NOT NULL,
	"return_date"	DATE,
	PRIMARY KEY("loan_id" AUTOINCREMENT),
	FOREIGN KEY("book_id") REFERENCES "Books"("book_id"),
	FOREIGN KEY("student_id") REFERENCES "Students"("student_id"),
	CHECK("due_date" >= "borrow_date"),
	CHECK("return_date" IS NULL OR "return_date" >= "borrow_date")
);
CREATE TABLE IF NOT EXISTS "Students" (
	"student_id"	INTEGER,
	"first_name"	VARCHAR(50) NOT NULL,
	"last_name"	VARCHAR(50) NOT NULL,
	"email"	VARCHAR(150) NOT NULL UNIQUE,
	"phone"	VARCHAR(20),
	"major"	VARCHAR(100) NOT NULL,
	"registration_date"	DATE NOT NULL,
	PRIMARY KEY("student_id" AUTOINCREMENT)
);
INSERT INTO "Authors" VALUES (1,'Laxmi Prasad','Devkota','Nepali');
INSERT INTO "Authors" VALUES (2,'John','Milton','English');
INSERT INTO "Authors" VALUES (3,'Subin','Bhattarai','Nepali');
INSERT INTO "Authors" VALUES (4,'Charles','Dickens','English');
INSERT INTO "Authors" VALUES (5,'Fyodor','Dostoevsky','Russian');
INSERT INTO "Authors" VALUES (6,'Leo','Tolstoy','Russian');
INSERT INTO "Authors" VALUES (7,'Antoine','de Saint-Exupéry','French');
INSERT INTO "Books" VALUES (101,1,'9789937942003','Muna Madan','Epic Poetry','Thuprai',2020,10,'A-101');
INSERT INTO "Books" VALUES (102,2,'9780241240618','Paradise Lost','Epic Poetry','Penguin Classics',2016,8,'A-102');
INSERT INTO "Books" VALUES (103,3,'9789937665810','Summer Love','Romance','FinePrint',2013,12,'B-101');
INSERT INTO "Books" VALUES (104,4,'9780141439600','A Tale of Two Cities','Historical Fiction','Penguin Classics',2003,7,'C-101');
INSERT INTO "Books" VALUES (105,5,'9780140449136','Crime and Punishment','Psychological Fiction','Penguin Classics',2003,9,'D-101');
INSERT INTO "Books" VALUES (106,6,'9780140447934','War and Peace','Historical Fiction','Penguin Classics',2007,6,'C-102');
INSERT INTO "Books" VALUES (107,7,'9780156012195','The Little Prince','Philosophical Fiction','Clarion Books',2000,15,'E-101');
INSERT INTO "Fines" VALUES (1,1,1.5,'2026-11-18',NULL);
INSERT INTO "Fines" VALUES (2,2,2,'2026-11-20','2026-11-21');
INSERT INTO "Fines" VALUES (3,3,5,'2026-11-27',NULL);
INSERT INTO "Fines" VALUES (4,4,1,'2026-11-20','2026-11-22');
INSERT INTO "Fines" VALUES (5,5,3,'2026-11-25',NULL);
INSERT INTO "Fines" VALUES (6,6,2.5,'2026-11-25','2026-11-26');
INSERT INTO "Fines" VALUES (7,7,3.5,'2026-11-28',NULL);
INSERT INTO "Loans" VALUES (1,1001,101,'2026-11-01','2026-11-15','2026-11-18');
INSERT INTO "Loans" VALUES (2,1002,102,'2026-11-02','2026-11-16','2026-11-20');
INSERT INTO "Loans" VALUES (3,1003,103,'2026-11-03','2026-11-17',NULL);
INSERT INTO "Loans" VALUES (4,1004,104,'2026-11-04','2026-11-18','2026-11-20');
INSERT INTO "Loans" VALUES (5,1005,105,'2026-11-05','2026-11-19',NULL);
INSERT INTO "Loans" VALUES (6,1006,106,'2026-11-06','2026-11-20','2026-11-25');
INSERT INTO "Loans" VALUES (7,1007,107,'2026-11-07','2026-11-21','2026-11-28');
INSERT INTO "Students" VALUES (1001,'James','Wilson','james@example.com','718-555-0101','Cybersecurity','2026-09-01');
INSERT INTO "Students" VALUES (1002,'Sarah','Miller','sarah@example.com','718-555-0102','Computer Science','2026-09-01');
INSERT INTO "Students" VALUES (1003,'Daniel','Lee','daniel@example.com','718-555-0103','Business','2026-09-02');
INSERT INTO "Students" VALUES (1004,'Emily','Brown','emily@example.com','718-555-0104','Nursing','2026-09-02');
INSERT INTO "Students" VALUES (1005,'David','Smith','david@example.com','718-555-0105','Mathematics','2026-09-03');
INSERT INTO "Students" VALUES (1006,'Sophia','Garcia','sophia@example.com','718-555-0106','Accounting','2026-09-03');
INSERT INTO "Students" VALUES (1007,'Michael','Chen','michael@example.com','718-555-0107','Information Technology','2026-09-04');
COMMIT;
