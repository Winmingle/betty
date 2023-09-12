import csv
from project import create_app, db
from project.models import Ailment  # Make sure to import your Ailment model

# Initialize the Flask app and database
app = create_app()
db.init_app(app)

# Define the path to your CSV-like data
csv_file = 'ailment_data.csv'

# Open the CSV file and insert data into the database
with open(csv_file, mode='r', newline='') as file:
    reader = csv.DictReader(file)
    for row in reader:
        ailment = Ailment(
            ailment_name=row['Ailments'],
            symptoms=row['Symptoms'],
            causes=row['Causes'],
            effects=row['Effects'],
            natural_treatments=row['Natural Treatments'],
            drugs=row['Drugs'],
            diets=row['Diets'],
            exercise=row['Exercise']
        )
        db.session.add(ailment)

# Commit the changes to the database
db.session.commit()

# Close the Flask app context
app.app_context().push()
