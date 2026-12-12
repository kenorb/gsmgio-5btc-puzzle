#!/bin/bash

# Script para testar senhas no blob AES do SalPhaselon
# Uso: ./test_password.sh "sua_senha_aqui"

if [ $# -eq 0 ]; then
    echo "Uso: $0 <senha>"
    echo ""
    echo "Exemplos:"
    echo "  $0 \"minhasenha\""
    echo "  $0 \"enter matrixsumlist\""
    echo ""
    echo "O script irá:"
    echo "  1. Calcular SHA256 da senha"
    echo "  2. Tentar descriptografar o blob AES do SalPhaselon"
    echo "  3. Se bem-sucedido, também tentar o blob do Cosmic Duality"
    exit 1
fi

PASSWORD="$1"
HASH=$(printf "%s" "$PASSWORD" | sha256sum | awk '{print $1}')

echo "========================================="
echo "Testando senha: $PASSWORD"
echo "Hash SHA256: $HASH"
echo "========================================="
echo ""

# Testar SalPhaselon
echo "[1/2] Tentando descriptografar SalPhaselon..."
RESULT_SAL=$(openssl enc -aes-256-cbc -d -a -in assets/salphaseion-assets/salphaselon_aes.txt -pass pass:$HASH 2>&1)
EXIT_CODE_SAL=$?

if [ $EXIT_CODE_SAL -eq 0 ] && ! echo "$RESULT_SAL" | grep -q "bad decrypt"; then
    echo "✅ SUCESSO NO SALPHASELON!"
    echo "========================================="
    echo "$RESULT_SAL"
    echo "========================================="
    echo ""
    
    # Se SalPhaselon funcionou, testar Cosmic Duality
    echo "[2/2] Tentando descriptografar Cosmic Duality..."
    RESULT_COS=$(openssl enc -aes-256-cbc -d -a -in assets/salphaseion-assets/cosmic_duality_aes.txt -pass pass:$HASH 2>&1)
    EXIT_CODE_COS=$?
    
    if [ $EXIT_CODE_COS -eq 0 ] && ! echo "$RESULT_COS" | grep -q "bad decrypt"; then
        echo "✅ SUCESSO NO COSMIC DUALITY!"
        echo "========================================="
        echo "$RESULT_COS"
        echo "========================================="
        echo ""
        echo "🎉🎉🎉 PARABÉNS! VOCÊ RESOLVEU O PUZZLE! 🎉🎉🎉"
    else
        echo "⚠️  Cosmic Duality falhou com esta senha"
        echo "Mas SalPhaselon funcionou! Continue tentando..."
    fi
else
    echo "❌ Senha incorreta para SalPhaselon"
    echo ""
    
    # Também testar diretamente no Cosmic Duality
    echo "[2/2] Tentando descriptografar Cosmic Duality..."
    RESULT_COS=$(openssl enc -aes-256-cbc -d -a -in assets/salphaseion-assets/cosmic_duality_aes.txt -pass pass:$HASH 2>&1)
    EXIT_CODE_COS=$?
    
    if [ $EXIT_CODE_COS -eq 0 ] && ! echo "$RESULT_COS" | grep -q "bad decrypt"; then
        echo "✅ SUCESSO NO COSMIC DUALITY!"
        echo "========================================="
        echo "$RESULT_COS"
        echo "========================================="
    else
        echo "❌ Senha incorreta para Cosmic Duality também"
    fi
fi

echo ""
echo "Dica: Tente variações como:"
echo "  - Com/sem espaços"
echo "  - Com/sem capitalização"
echo "  - Ordem diferente das palavras"
echo "  - Combinações com números da matriz"
