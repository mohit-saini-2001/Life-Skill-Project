from flask import request, session, redirect, url_for, render_template_string, make_response
from flask_restful import Resource

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "secret123"


class AdminLogin(Resource):
    def get(self):
        html =  '''
        <form method="post">
          <p><input type=text name=username placeholder="Username"></p>
          <p><input type=password name=password placeholder="Password"></p>
          <p><input type=submit value=Login></p>
        </form>
        '''
        response = make_response(render_template_string(html))
        response.headers['Content-Type'] = 'text/html'
        return response

    def post(self):
        error = None
        if request.method == 'POST':
            username = request.form.get('username')
            password = request.form.get('password')
            if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
                session['admin_logged_in'] = True
                return redirect('/admin')
            else:
                error = "Invalid credentials"
        html = render_template_string('''
        <form method="post">
          <p><input type=text name=username placeholder="Username"></p>
          <p><input type=password name=password placeholder="Password"></p>
          <p><input type=submit value=Login></p>
          {% if error %}<p style="color:red">{{ error }}</p>{% endif %}
        </form>
        ''', error=error)
        response = make_response(render_template_string(html))
        response.headers['Content-Type'] = 'text/html'
        return response


class AdminLogout(Resource):
    def get(self):
        session.pop('admin_logged_in', None)
        return redirect(url_for('admin_auth.adminlogin'))