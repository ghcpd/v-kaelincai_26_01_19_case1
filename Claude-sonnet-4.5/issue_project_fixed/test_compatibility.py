"""Comprehensive backward compatibility test."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from fake_useragent import UserAgent

print("Testing browser properties...")
ua = UserAgent()
browsers = ['chrome', 'firefox', 'safari', 'edge', 'random']
all_work = True

for b in browsers:
    try:
        result = getattr(ua, b)
        if isinstance(result, str) and len(result) > 0:
            print(f'✅ ua.{b} works')
        else:
            print(f'❌ ua.{b} returned invalid result')
            all_work = False
    except Exception as e:
        print(f'❌ ua.{b} failed: {e}')
        all_work = False

print('')
print('Testing aliases...')
aliases = {'google': 'chrome alias', 'ff': 'firefox alias'}
for alias, desc in aliases.items():
    try:
        result = getattr(ua, alias)
        if isinstance(result, str) and len(result) > 0:
            print(f'✅ ua.{alias} ({desc}) works')
        else:
            print(f'❌ ua.{alias} returned invalid result')
            all_work = False
    except Exception as e:
        print(f'❌ ua.{alias} failed: {e}')
        all_work = False

print('')
if all_work:
    print('✅ BACKWARD COMPATIBILITY VALIDATED: All existing APIs work correctly')
else:
    print('❌ Some compatibility issues detected')
