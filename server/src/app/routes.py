from flask import Blueprint, send_file, abort
import os

# Location of the routes.py file.
app_directory = os.path.dirname(os.path.abspath(__file__))

# Location of the build directory relative to the routes.py file.
build_directory = os.path.join(app_directory, '..', 'build')

print(f'build_directory relative to routes.py: {build_directory}')

main = Blueprint('main', __name__, static_folder=build_directory)

USER_ID_TAG = 'user_id'

def get_index_path():
    return main.static_folder  # Serve index.html from the build directory directly

@main.route('/')
@main.route('/<path:path>')
def serve_react_app(path=''):
    print(f'Received path: {path}')
    print(f'Current directory: {os.getcwd()}')
    print(f'static folder: {main.static_folder}')

    normalized_path = os.path.normpath(path)

    print(f'Normalized path: {normalized_path}')

    # Check if the file exists in the build directory
    full_file_path = os.path.join(main.static_folder, normalized_path)
    absolute_path = os.path.abspath(full_file_path)
    print(f'Checking full path: {full_file_path}')
    print(f'Absolute path: {absolute_path}')

    if path != "" and os.path.exists(full_file_path):
        print(f'Sending file: {full_file_path}')
        try:
            return send_file(full_file_path)
        except Exception as e:
            print(f'Error sending file: {e}')
            abort(404)
    else:
        print('Sending index.html')
        return send_file(os.path.join(main.static_folder, 'index.html'))
