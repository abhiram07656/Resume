from flask import Flask, request, send_file, render_template
from werkzeug.utils import secure_filename
import os
from fpdf import FPDF
from datetime import datetime
import tempfile

app = Flask(__name__)

# Configure upload folder
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

class PDF(FPDF):
    def header(self):
        # Logo or header content can go here
        pass
    
    def footer(self):
        # Footer content
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate-resume', methods=['POST'])
def generate_resume():
    try:
        # Get form data
        first_name = request.form.get('firstName', '')
        last_name = request.form.get('lastName', '')
        email = request.form.get('email', '')
        phone = request.form.get('phone', '')
        address = request.form.get('address', '')
        summary = request.form.get('summary', '')
        
        # Handle photo upload
        photo_path = None
        if 'photoUpload' in request.files:
            file = request.files['photoUpload']
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                photo_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(photo_path)
        
        # Get education data
        institutions = request.form.getlist('institution[]')
        degrees = request.form.getlist('degree[]')
        fields_of_study = request.form.getlist('fieldOfStudy[]')
        start_years = request.form.getlist('startYear[]')
        end_years = request.form.getlist('endYear[]')
        education_descriptions = request.form.getlist('educationDescription[]')
        
        # Get experience data
        companies = request.form.getlist('company[]')
        positions = request.form.getlist('position[]')
        start_dates = request.form.getlist('startDate[]')
        end_dates = request.form.getlist('endDate[]')
        experience_descriptions = request.form.getlist('experienceDescription[]')
        
        # Get skills
        skills_text = request.form.get('skills', '')
        skills = [skill.strip() for skill in skills_text.split(',') if skill.strip()]
        
        # Create PDF
        pdf = PDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        
        # Set font for the title
        pdf.set_font('Arial', 'B', 20)
        pdf.cell(0, 10, f"{first_name} {last_name}", ln=1)
        
        # Contact information
        pdf.set_font('Arial', '', 12)
        pdf.cell(0, 7, email, ln=1)
        pdf.cell(0, 7, phone, ln=1)
        pdf.cell(0, 7, address, ln=1)
        pdf.ln(10)
        
        # Add photo if uploaded
        if photo_path and os.path.exists(photo_path):
            pdf.image(photo_path, x=160, y=20, w=30)
        
        # Professional Summary
        pdf.set_font('Arial', 'B', 14)
        pdf.cell(0, 10, "Professional Summary", ln=1)
        pdf.set_font('Arial', '', 12)
        pdf.multi_cell(0, 7, summary)
        pdf.ln(10)
        
        # Education
        pdf.set_font('Arial', 'B', 14)
        pdf.cell(0, 10, "Education", ln=1)
        pdf.set_font('Arial', '', 12)
        
        for i in range(len(institutions)):
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 7, f"{degrees[i]} in {fields_of_study[i]}", ln=1)
            pdf.set_font('Arial', '', 12)
            pdf.cell(0, 7, institutions[i], ln=1)
            pdf.cell(0, 7, f"{start_years[i]} - {end_years[i]}", ln=1)
            pdf.multi_cell(0, 7, education_descriptions[i])
            pdf.ln(5)
        
        # Experience
        pdf.set_font('Arial', 'B', 14)
        pdf.cell(0, 10, "Experience", ln=1)
        pdf.set_font('Arial', '', 12)
        
        for i in range(len(companies)):
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 7, positions[i], ln=1)
            pdf.set_font('Arial', '', 12)
            pdf.cell(0, 7, companies[i], ln=1)
            pdf.cell(0, 7, f"{start_dates[i]} - {end_dates[i]}", ln=1)
            pdf.multi_cell(0, 7, experience_descriptions[i])
            pdf.ln(5)
        
        # Skills
        if skills:
            pdf.set_font('Arial', 'B', 14)
            pdf.cell(0, 10, "Skills", ln=1)
            pdf.set_font('Arial', '', 12)
            skills_str = ', '.join(skills)
            pdf.multi_cell(0, 7, skills_str)
        
        # Save PDF to a temporary file
        temp_pdf = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
        pdf_path = temp_pdf.name
        pdf.output(pdf_path)
        temp_pdf.close()
        
        # Clean up photo if it was uploaded
        if photo_path and os.path.exists(photo_path):
            os.remove(photo_path)
        
        # Send the PDF file
        return send_file(
            pdf_path,
            as_attachment=True,
            download_name=f"resume_{first_name}_{last_name}.pdf",
            mimetype='application/pdf'
        )
        
    except Exception as e:
        print(f"Error generating resume: {str(e)}")
        return "Error generating resume", 500

if __name__ == '__main__':
    app.run(debug=True)from flask import Flask, request, send_file, render_template
from werkzeug.utils import secure_filename
import os
from fpdf import FPDF
from datetime import datetime
import tempfile

app = Flask(__name__)

# Configure upload folder
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

class PDF(FPDF):
    def header(self):
        # Logo or header content can go here
        pass
    
    def footer(self):
        # Footer content
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate-resume', methods=['POST'])
def generate_resume():
    try:
        # Get form data
        first_name = request.form.get('firstName', '')
        last_name = request.form.get('lastName', '')
        email = request.form.get('email', '')
        phone = request.form.get('phone', '')
        address = request.form.get('address', '')
        summary = request.form.get('summary', '')
        
        # Handle photo upload
        photo_path = None
        if 'photoUpload' in request.files:
            file = request.files['photoUpload']
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                photo_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(photo_path)
        
        # Get education data
        institutions = request.form.getlist('institution[]')
        degrees = request.form.getlist('degree[]')
        fields_of_study = request.form.getlist('fieldOfStudy[]')
        start_years = request.form.getlist('startYear[]')
        end_years = request.form.getlist('endYear[]')
        education_descriptions = request.form.getlist('educationDescription[]')
        
        # Get experience data
        companies = request.form.getlist('company[]')
        positions = request.form.getlist('position[]')
        start_dates = request.form.getlist('startDate[]')
        end_dates = request.form.getlist('endDate[]')
        experience_descriptions = request.form.getlist('experienceDescription[]')
        
        # Get skills
        skills_text = request.form.get('skills', '')
        skills = [skill.strip() for skill in skills_text.split(',') if skill.strip()]
        
        # Create PDF
        pdf = PDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        
        # Set font for the title
        pdf.set_font('Arial', 'B', 20)
        pdf.cell(0, 10, f"{first_name} {last_name}", ln=1)
        
        # Contact information
        pdf.set_font('Arial', '', 12)
        pdf.cell(0, 7, email, ln=1)
        pdf.cell(0, 7, phone, ln=1)
        pdf.cell(0, 7, address, ln=1)
        pdf.ln(10)
        
        # Add photo if uploaded
        if photo_path and os.path.exists(photo_path):
            pdf.image(photo_path, x=160, y=20, w=30)
        
        # Professional Summary
        pdf.set_font('Arial', 'B', 14)
        pdf.cell(0, 10, "Professional Summary", ln=1)
        pdf.set_font('Arial', '', 12)
        pdf.multi_cell(0, 7, summary)
        pdf.ln(10)
        
        # Education
        pdf.set_font('Arial', 'B', 14)
        pdf.cell(0, 10, "Education", ln=1)
        pdf.set_font('Arial', '', 12)
        
        for i in range(len(institutions)):
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 7, f"{degrees[i]} in {fields_of_study[i]}", ln=1)
            pdf.set_font('Arial', '', 12)
            pdf.cell(0, 7, institutions[i], ln=1)
            pdf.cell(0, 7, f"{start_years[i]} - {end_years[i]}", ln=1)
            pdf.multi_cell(0, 7, education_descriptions[i])
            pdf.ln(5)
        
        # Experience
        pdf.set_font('Arial', 'B', 14)
        pdf.cell(0, 10, "Experience", ln=1)
        pdf.set_font('Arial', '', 12)
        
        for i in range(len(companies)):
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 7, positions[i], ln=1)
            pdf.set_font('Arial', '', 12)
            pdf.cell(0, 7, companies[i], ln=1)
            pdf.cell(0, 7, f"{start_dates[i]} - {end_dates[i]}", ln=1)
            pdf.multi_cell(0, 7, experience_descriptions[i])
            pdf.ln(5)
        
        # Skills
        if skills:
            pdf.set_font('Arial', 'B', 14)
            pdf.cell(0, 10, "Skills", ln=1)
            pdf.set_font('Arial', '', 12)
            skills_str = ', '.join(skills)
            pdf.multi_cell(0, 7, skills_str)
        
        # Save PDF to a temporary file
        temp_pdf = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
        pdf_path = temp_pdf.name
        pdf.output(pdf_path)
        temp_pdf.close()
        
        # Clean up photo if it was uploaded
        if photo_path and os.path.exists(photo_path):
            os.remove(photo_path)
        
        # Send the PDF file
        return send_file(
            pdf_path,
            as_attachment=True,
            download_name=f"resume_{first_name}_{last_name}.pdf",
            mimetype='application/pdf'
        )
        
    except Exception as e:
        print(f"Error generating resume: {str(e)}")
        return "Error generating resume", 500

if __name__ == '__main__':
    app.run(debug=True)