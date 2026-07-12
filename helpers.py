from functools import wraps
from flask import session, redirect


def login_required(f):
    """
    Require users to be logged in.
    """

    @wraps(f)
    def decorated_function(*args, **kwargs):

        if session.get("user_id") is None:
            return redirect("/login")

        return f(*args, **kwargs)

    return decorated_function