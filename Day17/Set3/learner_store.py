import pyodbc

from pymongo import MongoClient
from concurrent.futures import ThreadPoolExecutor


# SQL Server Connection
def sql_connection():

    return pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=LearningDB;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )


# MongoDB Connection
client = MongoClient("mongodb://localhost:27017")

database = client["LearningDB"]

feedback_collection = database["feedback"]

activity_collection = database["activity_logs"]


# Learner DAO
class LearnerDAO:

    def get_progress(self, learner_id):

        conn = sql_connection()

        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM vw_learner_progress "
            "WHERE learner_id = ?",
            learner_id
        )

        result = cursor.fetchall()

        conn.close()

        return result


# Feedback Repository
class FeedbackRepository:

    def add_feedback(self, feedback):

        result = feedback_collection.insert_one(feedback)

        print("Feedback added:", result.inserted_id)


    def get_feedback(self, learner_id):

        return list(
            feedback_collection.find(
                {"learner_id": learner_id}
            )
        )


    def update_feedback(self, feedback_id, comment):

        feedback_collection.update_one(

            {"feedback_id": feedback_id},

            {"$set": {"comment": comment}}

        )

        print("Feedback updated")


    def delete_feedback(self, feedback_id):

        feedback_collection.delete_one(
            {"feedback_id": feedback_id}
        )

        print("Feedback deleted")


# Activity Logger
class ActivityLogger:

    def log_activity(self, learner_id, activity):

        activity_collection.insert_one({

            "learner_id": learner_id,

            "activity": activity

        })

        print("Activity recorded")


# Learner Service
class LearnerService:

    def __init__(self):

        self.dao = LearnerDAO()

        self.feedback = FeedbackRepository()

        self.activity = ActivityLogger()


    def get_dashboard(self, learner_id):

        progress = self.dao.get_progress(learner_id)

        feedback = self.feedback.get_feedback(learner_id)

        return {

            "progress": progress,

            "feedback": feedback

        }


if __name__ == "__main__":

    service = LearnerService()

    print("Learner Progress:")

    print(service.dao.get_progress(1))


    # Add feedback
    service.feedback.add_feedback({

        "feedback_id": 10,

        "learner_id": 1,

        "course_id": 101,

        "rating": 5,

        "comment": "Amazing course"

    })


    # Retrieve feedback
    print("\nFeedback:")

    print(service.feedback.get_feedback(1))


    # Update feedback
    service.feedback.update_feedback(
        10,
        "Excellent learning experience"
    )


    # Activity logging
    service.activity.log_activity(
        1,
        "Completed Python Assignment"
    )


    # Dashboard
    print("\nDashboard:")

    print(service.get_dashboard(1))


    client.close()
