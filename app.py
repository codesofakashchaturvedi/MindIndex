from flask import Flask, render_template,request,jsonify,session,redirect,url_for,flash
from mailsender import send_my_mail
from knowledgetransfer import read_knowledge
from resultknowledge import save_result 
from captchagenerator import create_captcha
from graph import create_graphs
app = Flask(__name__)
UPLOAD_FOLDER = 'static'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
#setting secret key for session
app.secret_key="Akash@1408"
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/about')
def open_about():
    return render_template('about.html')
@app.route('/assessment')
def open_assessment():
    return render_template('assessment.html')
@app.route('/rassessment',methods=["POST"])
def open_rassessment():
    #Saving user data temporarily in session
    session["uname"]=request.form.get("Name")
    session["uemail"]=request.form.get("EmailId")
    session["ugender"]=request.form.get("Gender")
    session["uage"]=int(request.form.get("Age"))
    my_dict=read_knowledge()
    cur_qno=1
    #storing question number and initial marks in session
    session["cur_qno"]=cur_qno 
    session["total_marks"]=0
    total_questions=len(my_dict)
    process_per=(cur_qno*100)/total_questions
    return render_template('runassessment.html',data=my_dict[0],cqno=cur_qno,per=process_per,total_qcount=total_questions)
#to get next question on button click
@app.route('/process_assessment', methods=['POST'])
def next_assessment():
    btnvalue = request.form.get("btn", "").strip()
    selected_option = request.form.get("op")
    # Handle missing option safely
    if selected_option is None:
        flash("Please select an option before proceeding.")
        my_dict = read_knowledge()
        cur_qno = int(session.get("cur_qno"))
        total_questions = len(my_dict)
        process_per = (cur_qno * 100) / total_questions
        # Re-render the same question with error
        return render_template('runassessment.html',data=my_dict[cur_qno - 1],cqno=cur_qno,per=process_per,total_qcount=total_questions)
    # Now safe to convert to int
    cur_marks = int(selected_option)
    session["total_marks"] = int(session.get("total_marks")) + cur_marks
    if btnvalue == "Next":
        # Move to next question
        my_dict = read_knowledge()
        cur_qno = int(session.get("cur_qno")) + 1
        session["cur_qno"] = cur_qno
        total_questions = len(my_dict)
        process_per = (cur_qno * 100) / total_questions
        return render_template('runassessment.html',data=my_dict[cur_qno - 1],cqno=cur_qno,per=process_per,total_qcount=total_questions)
    else:
        # All questions answered — redirect to result
        return redirect(url_for('open_result', tmarks=session.get("total_marks")))
@app.route('/result')
def open_result():
    save_result() # saving a new result in knowldegebase excel
    return render_template('result.html')
@app.route('/cresult')
def open_cresult():
    create_graphs()
    return render_template('cresult.html')
@app.route('/advice')
def open_advice():
    return render_template('advice.html')
@app.route('/feedback')
def feedback():
    pname=create_captcha()
    return render_template('feedback.html', captcha_img_name=pname)
#route to generate new captcha image
@app.route('/getnew_captcha', methods=['GET'])
def new_captcha():
    pname=create_captcha()
    return jsonify(pname)
@app.route('/save_feedback', methods=['POST'])
def open_feedback():
    msg=""
    #reading and validating
    user_code=request.form.get("fcaptcha")
    or_code=session.get("code")
    if user_code==or_code:
        #read data from form
        name=request.form.get("Name")
        email=request.form.get("EmailId")
        gender=request.form.get("Gender")
        feedback=request.form.get("Feedback")
        #creating email message to owner
        mail_msg="Hi!, Admin,<br> A person with name "+name+" has submitted a feedback of your <b> Mental Health Assessment Portal</b>.<br> Details of the feedback are as follows:<br> <b> Name: </b>"+name+"<br><b> Email Id: </b>"+email+"<br><b> Gender: </b>"+gender+ "<br><b> Feedback Message is:</b>"+feedback+"<br><br><br>From-<br>Mental Health Assessor"
        # send email to owner
        send_my_mail(app,"akash2002ak@gmail.com","A feedback message received.",mail_msg)
        msg="Thanks for your valuable feedback. We will get back to you shortly"
    else:
        msg="Invalid Captcha Code"
    # generating new captcha
    pname=create_captcha()
    return render_template('feedback.html',captcha_img_name=pname,msg=msg)
@app.route('/developer')
def open_developer():
    return render_template('developer.html')
@app.route('/akash')
def open_akash():
    return render_template('akash.html')
@app.route('/ishita')
def open_ishita():
    return render_template('ishita.html')
@app.route('/saurabh')
def open_saurabh():
    return render_template('saurabh.html')
@app.route('/shubi')
def open_shubi():
    return render_template('shubi.html')
@app.route('/disclaimer')
def open_disclaimer():
    return render_template('disclaimer.html')

# to run the project.
if __name__ == '__main__':
    app.run(debug=True)