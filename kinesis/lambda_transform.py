import base64
import json

print('Loading function')

def lambda_handler(event, context):
    output = []

    for record in event['records']:
        print(record['recordId'])
        payload = base64.b64decode(record['data']).decode('utf-8')

        # Do custom processing on the payload here
        data = json.loads(payload)
        
        year   = data['timestamp'][0:4]
        month  = data['timestamp'][5:7]
        day    = data['timestamp'][8:10]
        hour   = data['timestamp'][11:13]
        minute = data['timestamp'][14:16]

        print(year, month, day, hour, minute)

        data.pop('timestamp')
        data['year'] = year
        data['month'] = month
        data['day'] = day
        data['hour'] = hour
        data['minute'] = minute
        # ---
 
        output_record = {
            'recordId': record['recordId'],
            'result': 'Ok',
            'data': base64.b64encode(json.dumps(data).encode('utf-8')).decode('utf-8')
        }
        output.append(output_record)

    print('Successfully processed {} records.'.format(len(event['records'])))

    return {'records': output}