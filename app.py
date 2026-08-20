from flask import Flask, render_template, request, session
import os
from yourappdb import query_db, get_db
from flask import g

app = Flask(__name__)
app.secret_key="any string"
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()
init_db()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route("/")
def hello_world():
    user = query_db('select * from contacts')
    the_username = "anonyme"
    one_user = query_db('select * from contacts where first_name = ?',
                [the_username], one=True)
    return render_template("hey.html", users=user, one_user=one_user, the_title="my title")
@app.route("/add_one_developpeur_specialite", methods=["GET","POST"])
def add_one_developpeur_specialite():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into developpeur_specialite (name) values (:name)",hey)
        user = query_db('select * from developpeur_specialite')

        return render_template("developpeur_specialiteform.html", developpeur_specialites=user, one_user=one_user, the_title="add new developpeur_specialite")


    user = query_db('select * from developpeur_specialite')
    one_user = query_db("select * from developpeur_specialite limit 1", one=True)
    return render_template("developpeur_specialiteform.html", developpeur_specialites=user, one_user=one_user, the_title="add new developpeur_specialite")

@app.route("/add_one_programminglanguage", methods=["GET","POST"])
def add_one_programminglanguage():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into programminglanguage (name) values (:name)",hey)
        user = query_db('select * from programminglanguage')

        return render_template("programminglanguageform.html", programminglanguages=user, one_user=one_user, the_title="add new programminglanguage")


    user = query_db('select * from programminglanguage')
    one_user = query_db("select * from programminglanguage limit 1", one=True)
    return render_template("programminglanguageform.html", programminglanguages=user, one_user=one_user, the_title="add new programminglanguage")

@app.route("/add_one_rencontre_technologique", methods=["GET","POST"])
def add_one_rencontre_technologique():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesprogramminglanguage= query_db("select * from programminglanguage")

        one_user = query_db("insert into rencontre_technologique (programminglanguage_id,date,title,description) values (:programminglanguage_id,:date,:title,:description)",hey)
        user = query_db('select * from rencontre_technologique')

        return render_template("rencontre_technologiqueform.html", rencontre_technologiques=user, one_user=one_user, the_title="add new rencontre_technologique", touslesprogramminglanguage=touslesprogramminglanguage)


    touslesprogramminglanguage= query_db("select * from programminglanguage")

    user = query_db('select * from rencontre_technologique')
    one_user = query_db("select * from rencontre_technologique limit 1", one=True)
    return render_template("rencontre_technologiqueform.html", rencontre_technologiques=user, one_user=one_user, the_title="add new rencontre_technologique", touslesprogramminglanguage=touslesprogramminglanguage)

@app.route("/add_one_rencontre_participants", methods=["GET","POST"])
def add_one_rencontre_participants():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesrencontre_technologique= query_db("select * from rencontre_technologique")

        touslesuser= query_db("select * from user")

        one_user = query_db("insert into rencontre_participants (rencontre_technologique_id,user_id) values (:rencontre_technologique_id,:user_id)",hey)
        user = query_db('select * from rencontre_participants')

        return render_template("rencontre_participantsform.html", rencontre_participantss=user, one_user=one_user, the_title="add new rencontre_participants", touslesrencontre_technologique=touslesrencontre_technologique, touslesuser=touslesuser)


    touslesrencontre_technologique= query_db("select * from rencontre_technologique")

    touslesuser= query_db("select * from user")

    user = query_db('select * from rencontre_participants')
    one_user = query_db("select * from rencontre_participants limit 1", one=True)
    return render_template("rencontre_participantsform.html", rencontre_participantss=user, one_user=one_user, the_title="add new rencontre_participants", touslesrencontre_technologique=touslesrencontre_technologique, touslesuser=touslesuser)

@app.route("/add_one_book", methods=["GET","POST"])
def add_one_book():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)

        uploaded_file = request.files['pic']
        if uploaded_file.filename != '':
            uploaded_file.save(os.path.join('static/photos', uploaded_file.filename))

        hey["pic"]=uploaded_file.filename


        touslesdeveloppeur_specialite= query_db("select * from developpeur_specialite")

        one_user = query_db("insert into book (developpeur_specialite_id,title,author,description,pic) values (:developpeur_specialite_id,:title,:author,:description,:pic)",hey)
        user = query_db('select * from book')

        return render_template("bookform.html", books=user, one_user=one_user, the_title="add new book", touslesdeveloppeur_specialite=touslesdeveloppeur_specialite)


    touslesdeveloppeur_specialite= query_db("select * from developpeur_specialite")

    user = query_db('select * from book')
    one_user = query_db("select * from book limit 1", one=True)
    return render_template("bookform.html", books=user, one_user=one_user, the_title="add new book", touslesdeveloppeur_specialite=touslesdeveloppeur_specialite)

@app.route("/add_one_job", methods=["GET","POST"])
def add_one_job():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesdeveloppeur_specialite= query_db("select * from developpeur_specialite")

        touslesprogramming_language= query_db("select * from programming_language")

        one_user = query_db("insert into job (name,developpeur_specialite_id,programming_language_id,description,date) values (:name,:developpeur_specialite_id,:programming_language_id,:description,:date)",hey)
        user = query_db('select * from job')

        return render_template("jobform.html", jobs=user, one_user=one_user, the_title="add new job", touslesdeveloppeur_specialite=touslesdeveloppeur_specialite, touslesprogramming_language=touslesprogramming_language)


    touslesdeveloppeur_specialite= query_db("select * from developpeur_specialite")

    touslesprogramming_language= query_db("select * from programming_language")

    user = query_db('select * from job')
    one_user = query_db("select * from job limit 1", one=True)
    return render_template("jobform.html", jobs=user, one_user=one_user, the_title="add new job", touslesdeveloppeur_specialite=touslesdeveloppeur_specialite, touslesprogramming_language=touslesprogramming_language)

@app.route("/add_one_userapplyjob", methods=["GET","POST"])
def add_one_userapplyjob():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesuser= query_db("select * from user")

        touslesjob= query_db("select * from job")

        one_user = query_db("insert into userapplyjob (user_id,job_id) values (:user_id,:job_id)",hey)
        user = query_db('select * from userapplyjob')

        return render_template("userapplyjobform.html", userapplyjobs=user, one_user=one_user, the_title="add new userapplyjob", touslesuser=touslesuser, touslesjob=touslesjob)


    touslesuser= query_db("select * from user")

    touslesjob= query_db("select * from job")

    user = query_db('select * from userapplyjob')
    one_user = query_db("select * from userapplyjob limit 1", one=True)
    return render_template("userapplyjobform.html", userapplyjobs=user, one_user=one_user, the_title="add new userapplyjob", touslesuser=touslesuser, touslesjob=touslesjob)

@app.route("/add_one_user", methods=["GET","POST"])
def add_one_user():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescountry= query_db("select * from country")

        one_user = query_db("insert into user (username,email,password,phone,country_id) values (:username,:email,:password,:phone,:country_id)",hey)
        user = query_db('select * from user')

        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        session["current_user_id"]=last_user["id"]
        for x in ['username','email','password','phone','country_id']:
            session[x]=hey[x]


        return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


    touslescountry= query_db("select * from country")

    user = query_db('select * from user')
    one_user = query_db("select * from user limit 1", one=True)
    return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


@app.route("/user_sign_out", methods=["GET","POST"])
def user_sign_out():
    if request.method == 'POST':
        session["current_user_id"]=""
        for x in ['username','email','password','phone','country_id']:
            session[x]=""
        return redirect("/")


@app.route("/user_log_in", methods=["GET","POST"])
def user_login():
    if request.method == 'POST':
        hey=request.form
        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        try:
            session["current_user_id"]=last_user["id"]
            for x in ['username','email','password','phone','country_id']:
                session[x]=hey[x]
        except:
            return render_template("userlogin.html")
    return render_template("userlogin.html")
@app.route("/add_one_country", methods=["GET","POST"])
def add_one_country():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into country (name) values (:name)",hey)
        user = query_db('select * from country')

        return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country")


    user = query_db('select * from country')
    one_user = query_db("select * from country limit 1", one=True)
    return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country")

@app.route("/add_one_voicechanger", methods=["GET","POST"])
def add_one_voicechanger():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into voicechanger (name) values (:name)",hey)
        user = query_db('select * from voicechanger')

        return render_template("voicechangerform.html", voicechangers=user, one_user=one_user, the_title="add new voicechanger")


    user = query_db('select * from voicechanger')
    one_user = query_db("select * from voicechanger limit 1", one=True)
    return render_template("voicechangerform.html", voicechangers=user, one_user=one_user, the_title="add new voicechanger")

@app.route("/add_one_bookhascomment", methods=["GET","POST"])
def add_one_bookhascomment():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesuser= query_db("select * from user")

        touslesvoicechanger= query_db("select * from voicechanger")

        one_user = query_db("insert into bookhascomment (content,user_id,book_id,voicechanger_id,voice) values (:content,:user_id,:book_id,:voicechanger_id,:voice)",hey)
        user = query_db('select * from bookhascomment')

        return render_template("bookhascommentform.html", bookhascomments=user, one_user=one_user, the_title="add new bookhascomment", touslesuser=touslesuser, touslesvoicechanger=touslesvoicechanger)


    touslesuser= query_db("select * from user")

    touslesvoicechanger= query_db("select * from voicechanger")

    user = query_db('select * from bookhascomment')
    one_user = query_db("select * from bookhascomment limit 1", one=True)
    return render_template("bookhascommentform.html", bookhascomments=user, one_user=one_user, the_title="add new bookhascomment", touslesuser=touslesuser, touslesvoicechanger=touslesvoicechanger)

