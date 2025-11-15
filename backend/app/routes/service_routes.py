from flask import Blueprint, request, jsonify
from ..models.models import db, Service

service_bp = Blueprint('service_bp', __name__)

@service_bp.route('/', methods=['GET'])
def list_services():
    services = Service.query.all()
    return jsonify([
        {
            "id": s.id,
            "name": s.name,
            "url": s.url,
            "interval": s.interval,
            "last_status": s.last_status,
            "last_checked": s.last_checked
        } for s in services
    ])

@service_bp.route('/', methods=['POST'])
def add_service():
    data = request.json
    svc = Service(
        name=data['name'],
        url=data['url'],
        interval=data.get('interval', 5)
    )
    db.session.add(svc)
    db.session.commit()
    return jsonify({"message": "Service added", "id": svc.id})

@service_bp.route('/<int:service_id>', methods=['DELETE'])
def delete_service(service_id):
    svc = Service.query.get(service_id)
    if not svc:
        return jsonify({"error": "Not found"}), 404
    db.session.delete(svc)
    db.session.commit()
    return jsonify({"message": "Service deleted"})
