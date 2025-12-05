# Blogs.py
import hashlib
import json
from algosdk import mnemonic, account
from algosdk.transaction import PaymentTxn
from algosdk.v2client import algod


class Blogs:

    def __init__(self, titulo: str, descripcion: str, firma: str = "Ximena"):
        self.titulo = titulo
        self.descripcion = descripcion
        self.firma = firma

        # Lista para los comentarios
        self.comentarios = []

        # Conexión Algorand
        self.algod_address = "https://mainnet-api.algonode.cloud"
        self.algod_token = ""
        self.client = algod.AlgodClient(self.algod_token, self.algod_address)

        # Frase de 25 palabras (temporal)
        self.mnemo = (
            "torch sting increase fury crucial trash you pave gossip hammer wait "
            "icon cloth strong avoid run world stock mango carpet forward maid "
            "cool abandon wild"
        )
        self.private_key = mnemonic.to_private_key(self.mnemo)
        self.sender = account.address_from_private_key(self.private_key)

    # ====================================================
    # Añadir comentario al blog
    # ====================================================
    def añadirComentario(self, titulo: str, descripcion: str, firma: str = "Ximena"):
        comentario = {
            "titulo": titulo,
            "descripcion": descripcion,
            "firma": firma
        }
        self.comentarios.append(comentario)
        return comentario

    # ====================================================
    # Hash SHA256 de todo
    # ====================================================
    def generar_hash(self) -> str:
        base = f"{self.titulo}|{self.descripcion}|{self.firma}"

        for c in self.comentarios:
            base += f"|{c['titulo']}|{c['descripcion']}|{c['firma']}"

        return hashlib.sha256(base.encode()).hexdigest()

    # ====================================================
    # Enviar registro completo a Algorand
    # ====================================================    
    # 
    def enviar_a_blockchain(self) -> str:
        try:
            doc_hash = self.generar_hash()

            # ===========================
            # Construir texto legible
            # ===========================
            texto = f"BLOG:{doc_hash}\n"
            texto += f"TITULO:{self.titulo}\n"
            texto += f"DESCRIPCION:{self.descripcion}\n"
            texto += f"FIRMA:{self.firma}\n\n"
            texto += "COMENTARIOS:\n"

            for i, c in enumerate(self.comentarios, start=1):
                texto += f"{i}) {c['titulo']} | {c['descripcion']} | {c['firma']}\n"

            # Convertir a bytes
            note_field = texto.encode()

            params = self.client.suggested_params()

            txn = PaymentTxn(
                sender=self.sender,
                sp=params,
                receiver=self.sender,
                amt=0,
                note=note_field
            )

            signed_txn = txn.sign(self.private_key)
            txid = self.client.send_transaction(signed_txn)

            return txid

        except Exception as e:
            return f"Error al enviar a blockchain: {str(e)}"


    def __repr__(self):
        return f"<Blog titulo='{self.titulo}' comentarios={len(self.comentarios)}>"
