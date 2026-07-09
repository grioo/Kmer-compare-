import React, { useState } from 'react';

export default function KmerCompare() {
  const [searchQuery, setSearchQuery] = useState('');
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleSearch = async (e) => {
    e.preventDefault();
    if (!searchQuery) return;
    setLoading(true);
    
    try {
      const response = await fetch(`https://kmer-api.onrender.com/api/compare?query=${encodeURIComponent(searchQuery)}`);
      const data = await response.json();
      setResults(data.products || []);
    } catch (error) {
      console.error("Erreur lors de la récupération des prix:", error);
      alert("Impossible de joindre le serveur Kmer-api. Réessaye dans un instant.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif', maxWidth: '600px', margin: '0 auto' }}>
      <h1 style={{ textAlign: 'center', color: '#1e3a8a' }}>📊 KmerCompare</h1>
      <p style={{ textAlign: 'center', color: '#666' }}>Compare les prix des supermarchés en un clic</p>
      
      <form onSubmit={handleSearch} style={{ display: 'flex', gap: '10px', marginBottom: '20px' }}>
        <input
          type="text"
          placeholder="Ex: Huile de palme, Riz, Sucre..."
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          style={{ flex: 1, padding: '12px', borderRadius: '8px', border: '1px solid #ccc', fontSize: '16px' }}
        />
        <button 
          type="submit" 
          style={{ padding: '12px 20px', borderRadius: '8px', border: 'none', backgroundColor: '#2563eb', color: 'white', fontWeight: 'bold', fontSize: '16px' }}
        >
          {loading ? 'Recherche...' : 'Comparer'}
        </button>
      </form>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '15px' }}>
        {results.length === 0 && !loading && (
          <p style={{ textAlign: 'center', color: '#999', marginTop: '20px' }}>Entrez un produit pour lancer la comparaison.</p>
        )}
        
        {results.map((product, index) => (
          <div key={index} style={{ padding: '15px', borderRadius: '8px', border: '1px solid #e5e7eb', boxShadow: '0 2px 4px rgba(0,0,0,0.05)', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <div>
              <h3 style={{ margin: '0 0 5px 0', fontSize: '18px' }}>{product.name}</h3>
              <span style={{ backgroundColor: '#f3f4f6', padding: '4px 8px', borderRadius: '4px', fontSize: '12px', fontWeight: 'bold', color: '#4b5563' }}>
                {product.shop}
              </span>
            </div>
            <div style={{ fontSize: '20px', fontWeight: 'bold', color: '#16a34a' }}>
              {product.price.toLocaleString()} FCFA
            </div>
          </div>
        ))}
      </div>
    </div>
  );
                                           }
