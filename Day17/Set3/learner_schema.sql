CREATE DATABASE LearningDB;
GO

USE LearningDB;
GO

CREATE TABLE Learners (

    learner_id INT PRIMARY KEY,

    learner_name VARCHAR(100) NOT NULL

);


CREATE TABLE Enrolments (

    enrolment_id INT PRIMARY KEY,

    learner_id INT FOREIGN KEY
    REFERENCES Learners(learner_id),

    course_name VARCHAR(100),

    progress_percent DECIMAL(5,2)

);


INSERT INTO Learners VALUES
(1, 'Arun'),
(2, 'Priya'),
(3, 'Rahul');


INSERT INTO Enrolments VALUES
(101, 1, 'Python', 80),
(102, 2, 'Java', 60),
(103, 3, 'SQL', 90);


-- View
GO

CREATE VIEW vw_learner_progress AS

SELECT
    l.learner_id,
    l.learner_name,
    e.course_name,
    e.progress_percent

FROM Learners l

JOIN Enrolments e

ON l.learner_id = e.learner_id;

GO
