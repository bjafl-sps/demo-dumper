import regex as re

pattern = re.compile(r'^([0-9]{4})(?: )([\w\s]+)$', re.IGNORECASE | re.UNICODE)

samples = [
    '0100 Oslo',
    '1234 Bergen',
    '5678 Trondheim',
    '91011 InvalidNumber'
]

match = re.match(r'^([0-9]{4})(?: )([\w\s]+)$', samples[0])

for sample in samples:
    match = pattern.match(sample)
    if match:
        postal_code = match.group(1)
        city_name = match.group(2)
        print(f'Postal Code: {postal_code}, City Name: {city_name}')
    else:
        print(f'No match for: {sample}')

