from hid_mapping import mapping, uppercase_mapping


class Parser(object):

    @staticmethod
    def map(byte, modifier=None):
        m = uppercase_mapping if modifier else mapping
        if byte in m:
            return m[byte]
        return ''

    @staticmethod
    def find_diff(array_a, array_b):
        return [e for e in array_a if e not in array_b]

    def __init__(self):
        self.reset()

    def reset(self):
        self.lastKeys = []
        self.result = ''
        self.currentSnippet = ''

    def process_and_extract_hid_message(self, snippet):
        self.currentSnippet += snippet
        if "\n" in self.currentSnippet:
            snippet = self.currentSnippet.split("\n")[0]
            self.currentSnippet = self.currentSnippet.split("\n")[1]

        if not 'HID-' in snippet:
            return False

        if len(snippet) == 27:
            return snippet

        return False

    def extract_keys(self, hid_message):
        strings = hid_message.split('-')[1:]
        bytes = list(map(lambda i: int(i, 16) if i != '00' else None, strings))

        modifier = bytes[0]
        if modifier == 8:
            self.result += '{EJECT}'
            return 

        keys = bytes[1:]  # ignore modifier byte
        keys = [x for x in keys if x is not None]  # skip empty entries

        new_keys = Parser.find_diff(keys, self.lastKeys)
        self.lastKeys = keys  # save for the next comparison

        for k in new_keys:
            self.result += Parser.map(k, modifier)

    def put(self, snippet):
        hid_message = self.process_and_extract_hid_message(snippet)
        if hid_message:
            self.extract_keys(hid_message)

    def read(self):
        res = self.result
        self.result = ''
        return res


if __name__ == '__main__':
    p = Parser()
    p.put('HID-00-00-00-00-00-00-00-00')  # marker
    print(p.read())
    p.put('HID-00-00-1a-00-00-00-00-00')
    print(p.read())
    p.put('HID-00-00-1a-08-00-00-00-00')
    print(p.read())
    p.put('HID-00-00-1a-08-15-00-00-00')
    print(p.read())
    p.put('HID-00-00-15-08-00-00-00-00')
    print(p.read())
    p.put('HID-00-00-15-00-00-00-00-00')
    print(p.read())
    p.put('HID-00-00-00-00-00-00-00-00')
    print(p.read())
    p.put('HID-00-00-17-00-00-00-00-00')
    print(p.read())
    p.put('HID-00-00-00-00-00-00-00-00')
    print(p.read())
