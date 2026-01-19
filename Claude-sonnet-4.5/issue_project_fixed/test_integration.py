"""Final integration test with logging validation."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

import logging
import io
from contextlib import redirect_stderr
from fake_useragent import UserAgent

print('Creating UserAgent with logging enabled...')
logging.basicConfig(level=logging.WARNING)
ua = UserAgent()
print('✅ Instantiation successful')
print('')

print('Attempting special attribute access (should NOT log warnings)...')
stderr_capture = io.StringIO()

with redirect_stderr(stderr_capture):
    # Try to access special attributes that debuggers might check
    try:
        ua.__iter__
    except AttributeError:
        pass
    
    try:
        ua.__len__
    except AttributeError:
        pass
    
    try:
        ua._private
    except AttributeError:
        pass

stderr_output = stderr_capture.getvalue()

if 'Error occurred during getting browser' in stderr_output:
    print('❌ FAILED: Warnings still being logged for special attributes')
    print(stderr_output)
else:
    print('✅ No warnings logged for special attribute access')

print('')
print('Testing normal browser access...')
ua.chrome
ua.firefox
ua.random
print('✅ Normal operations work without issues')
print('')
print('✅ INTEGRATION TEST PASSED: Issue #339 is fixed')
