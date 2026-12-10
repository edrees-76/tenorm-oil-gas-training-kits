import json,sys
fig, path, caption_id, embed_caption, out = sys.argv[1:6]
code=open(path).read()
b=[{"$lid":"w","verb":"create","object":"node","engine":"widget","payload":{"parent":{"object":"file","id":"d1c2e72b-b1cb"},"code":code}},
   {"verb":"update","ref":{"object":"node","id":"a0aacce6-0c04"},"engine":"prose","payload":{"ops":[{"op":"insert","target":{"kind":"blocks","ids":[caption_id]},"side":"before","source":{"as":"markdown","blocks":{"dia":{"type":"embed","ref":"node/$lid:w","caption":embed_caption}},"from":{"kind":"inline","content":"<?claude block dia?>"}}}]}}]
open(out,'w').write(json.dumps(b,ensure_ascii=False))
print(len(code))
