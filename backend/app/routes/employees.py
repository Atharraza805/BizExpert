"""Employee routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Employee
from app.routes import paginate_query, parse_date
import csv, io

employees_bp = Blueprint('employees', __name__)


@employees_bp.route('/', methods=['GET'])
@jwt_required()
def list_employees():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    org_id = request.args.get('org_id')
    dept_id = request.args.get('dept_id')
    is_active = request.args.get('is_active', 'true')

    query = Employee.query
    if org_id:
        query = query.filter_by(organization_id=int(org_id))
    if dept_id:
        query = query.filter_by(department_id=int(dept_id))
    if is_active.lower() == 'true':
        query = query.filter_by(is_active=True)
    query = query.order_by(Employee.full_name)
    return jsonify(paginate_query(query, page, per_page)), 200


@employees_bp.route('/', methods=['POST'])
@jwt_required()
def create_employee():
    data = request.get_json() or {}
    if not data.get('organization_id') or not data.get('full_name'):
        return jsonify({'error': 'full_name and organization_id are required'}), 400

    emp = Employee(
        employee_id=data.get('employee_id', f"EMP{Employee.query.count()+1:04d}"),
        full_name=data['full_name'],
        email=data.get('email'),
        phone=data.get('phone'),
        department_id=data.get('department_id'),
        organization_id=data['organization_id'],
        position=data.get('position'),
        attendance_pct=float(data.get('attendance_pct', 100)),
        performance_score=float(data.get('performance_score', 0)),
        task_completion_rate=float(data.get('task_completion_rate', 0)),
        training_status=data.get('training_status', 'not_started'),
        hire_date=parse_date(data.get('hire_date')),
    )
    db.session.add(emp)
    db.session.commit()
    return jsonify({'employee': emp.to_dict()}), 201


@employees_bp.route('/<int:emp_id>', methods=['GET'])
@jwt_required()
def get_employee(emp_id):
    emp = Employee.query.get_or_404(emp_id)
    return jsonify({'employee': emp.to_dict()}), 200


@employees_bp.route('/<int:emp_id>', methods=['PUT'])
@jwt_required()
def update_employee(emp_id):
    emp = Employee.query.get_or_404(emp_id)
    data = request.get_json() or {}
    for field in ['full_name', 'email', 'phone', 'department_id', 'position',
                  'attendance_pct', 'performance_score', 'task_completion_rate',
                  'training_status', 'hire_date', 'is_active']:
        if field in data:
            setattr(emp, field, data[field])
    db.session.commit()
    return jsonify({'employee': emp.to_dict()}), 200


@employees_bp.route('/<int:emp_id>', methods=['DELETE'])
@jwt_required()
def delete_employee(emp_id):
    emp = Employee.query.get_or_404(emp_id)
    emp.is_active = False
    db.session.commit()
    return jsonify({'message': 'Employee deactivated'}), 200


@employees_bp.route('/import-csv', methods=['POST'])
@jwt_required()
def import_csv():
    org_id = request.form.get('organization_id')
    if not org_id or 'file' not in request.files:
        return jsonify({'error': 'organization_id and file required'}), 400

    file = request.files['file']
    stream = io.StringIO(file.stream.read().decode('utf-8'))
    reader = csv.DictReader(stream)
    imported, errors = 0, []

    for i, row in enumerate(reader, 1):
        try:
            emp = Employee(
                employee_id=row.get('employee_id', f"EMP{i:04d}"),
                full_name=row['full_name'],
                email=row.get('email'),
                phone=row.get('phone'),
                position=row.get('position'),
                department_id=int(row['department_id']) if row.get('department_id') else None,
                organization_id=int(org_id),
                attendance_pct=float(row.get('attendance_pct', 100)),
                performance_score=float(row.get('performance_score', 0)),
                task_completion_rate=float(row.get('task_completion_rate', 0)),
                training_status=row.get('training_status', 'not_started'),
            )
            db.session.add(emp)
            imported += 1
        except Exception as e:
            errors.append({'row': i, 'error': str(e)})

    db.session.commit()
    return jsonify({'imported': imported, 'errors': errors}), 200

