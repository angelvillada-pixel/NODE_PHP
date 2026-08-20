const express = require('express');
const { Pool } = require('pg');
const app = express(); app.use(express.json());
const pool = new Pool({ host: process.env.DB_HOST||'db', port: process.env.DB_PORT||5432, user: process.env.DB_USER||'postgres', password: process.env.DB_PASSWORD||'postgres', database: process.env.DB_NAME||'apidb' });
pool.query("CREATE TABLE IF NOT EXISTS usuarios (id SERIAL PRIMARY KEY, nombre VARCHAR(100) NOT NULL, email VARCHAR(100) UNIQUE NOT NULL, creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP)").catch(e=>console.error(e));
app.get("/health",(req,res)=>res.json({status:"OK",timestamp:new Date()}));
app.get("/usuarios",async(req,res)=>{ try{const r=await pool.query("SELECT * FROM usuarios ORDER BY id DESC"); res.json(r.rows);}catch(e){res.status(500).json({error:e.message});}});
app.post("/usuarios",async(req,res)=>{ try{const{nombre,email}=req.body; const r=await pool.query("INSERT INTO usuarios(nombre,email) VALUES($1,$2) RETURNING *",[nombre,email]); res.status(201).json(r.rows[0]);}catch(e){res.status(500).json({error:e.message});}});
const PORT=process.env.PORT||3000; app.listen(PORT,()=>console.log("API en puerto "+PORT));
