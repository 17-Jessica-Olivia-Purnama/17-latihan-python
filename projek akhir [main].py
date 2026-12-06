from flask import Flask, jsonify, request, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///device_tracker.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

KELAS_XI = [
    'XI DPIB 1', 'XI DPIB 2',
    'XI TKJ 1', 'XI TKJ 2',
    'XI TITL 1', 'XI TITL 2', 'XI TITL 3',
    'XI TAV 1', 'XI TAV 2',
    'XI TOI 1', 'XI TOI 2',
    'XI TKR 1', 'XI TKR 2', 'XI TKR 3',
    'XI TPM 1', 'XI TPM 2', 'XI TPM 3', 'XI TPM 4',
    'XI KIMIA INDUSTRI 1', 'XI KIMIA INDUSTRI 2',
    'XI TKP 1', 'XI TKP 2',
]


class Device(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    owner_name = db.Column(db.String(100), nullable=False)
    kelas = db.Column(db.String(50), nullable=False, default='XI TKJ 1')
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone_number = db.Column(db.String(20), unique=True, nullable=False)
    latitude = db.Column(db.Float, default=0.0)
    longitude = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default='Offline')

    def to_dict(self):
        return {
            'id': self.id,
            'owner_name': self.owner_name,
            'kelas': self.kelas,
            'email': self.email,
            'phone_number': self.phone_number,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'status': self.status
        }


with app.app_context():
    db.create_all()


@app.route('/')
def index():
    return render_template('index.html', kelas_list=KELAS_XI)


@app.route('/api/devices', methods=['GET'])
def get_all_devices():
    kelas_filter = request.args.get('kelas')
    if kelas_filter:
        devices = Device.query.filter_by(kelas=kelas_filter).all()
    else:
        devices = Device.query.all()

    kelas_order = {nama_kelas: idx for idx, nama_kelas in enumerate(KELAS_XI)}
    fallback_idx = len(KELAS_XI)

    devices_sorted = sorted(
        devices,
        key=lambda d: (
            kelas_order.get(d.kelas or '', fallback_idx),
            (d.kelas or '').lower(),
            (d.owner_name or '').strip().lower(),
            d.id
        )
    )

    return jsonify([d.to_dict() for d in devices_sorted]), 200


@app.route('/api/device/<int:device_id>', methods=['DELETE'])
def delete_device(device_id):
    device = Device.query.get(device_id)
    if not device:
        return jsonify({'error': 'Perangkat tidak ditemukan'}), 404

    db.session.delete(device)
    db.session.commit()
    return jsonify({'message': 'Perangkat berhasil dihapus', 'id': device_id}), 200


@app.route('/map')
def live_map():
    return render_template('map.html', kelas_list=KELAS_XI)


@app.route('/api/device', methods=['POST'])
def register_or_update_device():
    data = request.json or {}
    email = data.get('email')

    if not email:
        return jsonify({'error': 'Email wajib diisi'}), 400

    device = Device.query.filter_by(email=email).first()

    if not device:
        device = Device(
            owner_name=data.get('owner_name', 'Unknown'),
            kelas=data.get('kelas', 'XI TKJ 1'),
            email=email,
            phone_number=data.get('phone_number', '-'),
            latitude=data.get('latitude', 0.0),
            longitude=data.get('longitude', 0.0),
            status=data.get('status', 'Online')
        )
        db.session.add(device)
    else:
        device.owner_name = data.get('owner_name', device.owner_name)
        device.kelas = data.get('kelas', device.kelas)
        device.phone_number = data.get('phone_number', device.phone_number)
        device.latitude = data.get('latitude', device.latitude)
        device.longitude = data.get('longitude', device.longitude)
        device.status = data.get('status', device.status)

    db.session.commit()
    return jsonify({'message': 'Data perangkat berhasil diperbarui', 'device': device.to_dict()}), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
