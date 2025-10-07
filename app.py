from flask import Flask, render_template, Response
from flask_socketio import SocketIO
#import piconzero as pz
#from camera import Camera

app = Flask(__name__)
socketio = SocketIO(app)
#camera = Camera()

# Initialize PiCon Zero
#pz.init()

@app.route('/')
def index():
    return render_template('index.html')

#def gen():
#    while True:
#        frame = camera.get_frame()
#        if frame:
#            yield (b'--frame\r\n'
#                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/video_feed')
def video_feed():
    return ""
    return Response(gen(), mimetype='multipart/x-mixed-replace; boundary=frame')

# Handle motor commands
#@socketio.on('motor_command')
#def handle_motor_command(data):
    #left = int(data['left'])
    #right = int(data['right'])
    #pz.setMotor(0, left)
    #pz.setMotor(1, right)

# Optionally handle servos
#@socketio.on('servo_command')
#def handle_servo_command(data):
    #channel = int(data['channel'])
    #angle = int(data['angle'])
    #pz.setServo(channel, angle)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)
