const {timingSafeEqual}=require('node:crypto');
const allowed=new Set(['CRM','EMAIL','CALENDAR','DOCUMENTS','ENRICHMENT','MEETINGS','MESSAGING','KNOWLEDGE']);
module.exports=async function(req,res){
res.setHeader('Cache-Control','no-store');
if(req.method!=='POST')return res.status(405).json({error:'POST required'});
const secret=process.env.MCP_ADMIN_TOKEN||'';const provided=req.headers.authorization||'';const expected='Bearer '+secret;
if(secret.length<32||Buffer.byteLength(provided)!==Buffer.byteLength(expected)||!timingSafeEqual(Buffer.from(provided),Buffer.from(expected)))return res.status(401).json({error:'Admin authorization required'});
const service=req.body?.service;if(!allowed.has(service))return res.status(400).json({error:'Unknown service'});
const endpoint=process.env['MCP_'+service+'_URL'];if(!endpoint)return res.status(409).json({error:'Not configured'});
let client;try{const url=new URL(endpoint);if(url.protocol!=='https:'||url.username||url.password)throw Error('invalid endpoint');
const {Client}=await import('@modelcontextprotocol/sdk/client/index.js');const {StreamableHTTPClientTransport}=await import('@modelcontextprotocol/sdk/client/streamableHttp.js');
const token=process.env['MCP_'+service+'_TOKEN'];const transport=new StreamableHTTPClientTransport(url,{requestInit:{headers:token?{Authorization:'Bearer '+token}:{},redirect:'error'},fetch: (input,init)=>fetch(input,{...init,redirect:'error',signal:AbortSignal.timeout(8000)})});
client=new Client({name:'sales-control-discovery',version:'1.0.0'});await client.connect(transport);const result=await client.listTools();return res.json({tools:result.tools.map(t=>t.name).slice(0,100),more:!!result.nextCursor});
}catch{return res.status(502).json({error:'MCP discovery failed; check server URL, authentication and transport'});}finally{if(client)try{await client.close()}catch{}}};