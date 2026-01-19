"""Test core fix for special attributes."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from fake_useragent import UserAgent

ua = UserAgent()
errors_raised = 0
special_attrs = ['__iter__', '__len__', '__contains__', '_private', '__call__']

print('Testing special attribute handling...')
print('')

for attr in special_attrs:
    try:
        getattr(ua, attr)
        print(f'❌ FAILED: {attr} should raise AttributeError')
    except AttributeError:
        errors_raised += 1
        print(f'✅ {attr}: Correctly raised AttributeError')

print('')
print(f'Result: {errors_raised}/{len(special_attrs)} special attributes correctly handled')
if errors_raised == len(special_attrs):
    print('✅ CORE FIX VALIDATED: All special attributes properly handled')
else:
    print(f'❌ FAILED: Only {errors_raised}/{len(special_attrs)} attributes handled correctly')
