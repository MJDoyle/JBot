const socket = io();

function sendMotor(left, right) {
    socket.emit('motor_command', { left: left, right: right });
}

function sendServo(channel, angle) {
    socket.emit('servo_command', { channel: channel, angle: angle });
}