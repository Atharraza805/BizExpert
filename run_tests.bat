@echo off
echo Running BizExpert Automated Pytest Suite...
cd /d %~dp0backend
python -m pytest tests/test_expert_system.py -v
pause

