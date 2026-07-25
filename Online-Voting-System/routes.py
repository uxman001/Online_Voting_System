from flask import render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from admin_forms import PollForm
from app import app
from forms import RegisterForm, LoginForm
from extensions import db
from admin_forms import PollForm, OptionForm
from models import User, Poll, Option, Vote
from datetime import datetime

@app.route("/vote/<int:poll_id>/<int:option_id>")
@login_required
def vote(poll_id, option_id):
    poll = Poll.query.get_or_404(poll_id)

    if poll.start_time and datetime.now() < poll.start_time:
        flash("Voting has not started yet.", "warning")
        return redirect(url_for("polls"))

    if poll.end_time and datetime.now() > poll.end_time:
        flash("Voting has ended.", "warning")
        return redirect(url_for("polls"))

    existing_vote = Vote.query.filter_by(
        user_id=current_user.id,
        poll_id=poll_id
    ).first()

    if existing_vote:
        flash("You have already voted.", "warning")
        return redirect(url_for("polls"))

    vote = Vote(
        user_id=current_user.id,
        poll_id=poll_id,
        option_id=option_id
    )

    db.session.add(vote)
    db.session.commit()

    flash("Vote recorded successfully!", "success")

    return redirect(url_for("polls"))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    form = RegisterForm()

    if form.validate_on_submit():

        user = User.query.filter_by(email=form.email.data).first()

        if user:
            flash("Email already exists.", "danger")
            return redirect(url_for("register"))

        new_user = User(
            username=form.username.data,
            email=form.email.data
        )

        new_user.set_password(form.password.data)

        db.session.add(new_user)
        db.session.commit()

        flash("Registration Successful! Please Login.", "success")

        return redirect(url_for("login"))

    return render_template("register.html", form=form)


@app.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    form = LoginForm()

    if form.validate_on_submit():

        user = User.query.filter_by(email=form.email.data).first()

        if user and user.check_password(form.password.data):

            login_user(user)

            flash("Login Successful!", "success")

            if user.role == "admin":
                return redirect(url_for("admin"))
            else:
                return redirect(url_for("dashboard"))

        flash("Invalid Email or Password", "danger")

    return render_template("login.html", form=form)


@app.route("/dashboard")
@login_required
def dashboard():
    print(current_user.username)
    print(current_user.role)
    return render_template("dashboard.html")


@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash("Logged out successfully.", "info")

    return redirect(url_for("home"))

@app.route("/admin")
@login_required
def admin():

    if current_user.role != "admin":
        flash("Access Denied", "danger")
        return redirect(url_for("dashboard"))

    polls = Poll.query.all()

    total_users = User.query.count()
    total_polls = Poll.query.count()
    total_votes = Vote.query.count()
    active_polls = Poll.query.filter_by(is_active=True).count()

    return render_template(
        "admin_dashboard.html",
        polls=polls,
        total_users=total_users,
        total_polls=total_polls,
        total_votes=total_votes,
        active_polls=active_polls,
        now = datetime.utcnow()
    )

@app.route("/create_poll", methods=["GET", "POST"])
@login_required
def create_poll():

    if current_user.role != "admin":
        return redirect(url_for("dashboard"))

    form = PollForm()

    if form.validate_on_submit():

        poll = Poll(
            title=form.title.data,
            description=form.description.data,
            start_time=form.start_time.data,
            end_time=form.end_time.data 
        )

        db.session.add(poll)
        db.session.commit()

        flash("Poll Created Successfully")

        return redirect(url_for("admin"))

    return render_template(
        "create_poll.html",
        form=form
    )

@app.route("/delete_poll/<int:id>")
@login_required
def delete_poll(id):

    if current_user.role != "admin":
        return redirect(url_for("dashboard"))

    poll = Poll.query.get_or_404(id)

    db.session.delete(poll)
    db.session.commit()

    flash("Poll Deleted")

    return redirect(url_for("admin"))

@app.route("/add_option/<int:poll_id>", methods=["GET", "POST"])
@login_required
def add_option(poll_id):

    if current_user.role != "admin":
        return redirect(url_for("dashboard"))

    poll = Poll.query.get_or_404(poll_id)

    form = OptionForm()

    if form.validate_on_submit():

        option = Option(
            option_text=form.option_text.data,
            poll_id=poll.id
        )

        db.session.add(option)
        db.session.commit()

        flash("Option Added Successfully", "success")

        return redirect(url_for("admin"))

    return render_template(
        "add_option.html",
        form=form,
        poll=poll
    )

from datetime import datetime

@app.route("/polls")
@login_required
def polls():

    active_polls = Poll.query.filter_by(is_active=True).all()

    return render_template(
        "polls.html",
        polls=active_polls,
        now=datetime.now()
    )

@app.route("/results/<int:poll_id>")
@login_required
def results(poll_id):

    poll = Poll.query.get_or_404(poll_id)

    # Only show results if enabled or user is admin
    if not poll.show_results and current_user.role != "admin":
        flash("Results are not available yet.", "warning")
        return redirect(url_for("polls"))

    total_votes = Vote.query.filter_by(poll_id=poll.id).count()

    results = []

    for option in poll.options:

        votes = Vote.query.filter_by(
            poll_id=poll.id,
            option_id=option.id
        ).count()

        percentage = 0

        if total_votes > 0:
            percentage = round((votes / total_votes) * 100, 2)

        results.append({
            "option": option.option_text,
            "votes": votes,
            "percentage": percentage
        })

    return render_template(
        "results.html",
        poll=poll,
        total_votes=total_votes,
        results=results
    )

@app.route("/show_results/<int:id>")
@login_required
def show_results(id):

    if current_user.role != "admin":
        return redirect(url_for("dashboard"))

    poll = Poll.query.get_or_404(id)

    poll.show_results = True

    db.session.commit()

    flash("Results are now visible.", "success")

    return redirect(url_for("admin"))

@app.route("/hide_results/<int:id>")
@login_required
def hide_results(id):

    if current_user.role != "admin":
        return redirect(url_for("dashboard"))

    poll = Poll.query.get_or_404(id)

    poll.show_results = False

    db.session.commit()

    flash("Results are now hidden.", "info")

    return redirect(url_for("admin"))

@app.route("/edit_poll/<int:id>", methods=["GET", "POST"])
@login_required
def edit_poll(id):

    if current_user.role != "admin":
        return redirect(url_for("dashboard"))

    poll = Poll.query.get_or_404(id)

    form = PollForm(obj=poll)

    if form.validate_on_submit():

        poll.title = form.title.data
        poll.description = form.description.data
        poll.start_time = form.start_time.data
        poll.end_time = form.end_time.data

        db.session.commit()

        flash("Poll updated successfully.", "success")

        return redirect(url_for("admin"))

    return render_template(
        "edit_poll.html",
        form=form,
        poll=poll
    )

@app.route("/delete_option/<int:id>")
@login_required
def delete_option(id):

    if current_user.role != "admin":
        return redirect(url_for("dashboard"))

    option = Option.query.get_or_404(id)

    db.session.delete(option)
    db.session.commit()

    flash("Option deleted successfully.", "success")

    return redirect(url_for("admin"))