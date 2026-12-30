
import random

def random_dna_list(length):
    base_nucleotidica = ['A', 'C', 'G', 'T']
    return [random.choice(base_nucleotidica) for _ in range(length)] 

def create_complementary(sequenza_DNA):
    complementari_dict = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
    return [complementari_dict[nucleotide] for nucleotide in sequenza_DNA]

def is_complementary(sequenza_DNA1, sequenza_DNA2):
    complementari_dict = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
    for nucleotide1, nucleotide2 in zip(sequenza_DNA1, sequenza_DNA2):
        if complementari_dict[nucleotide1] != nucleotide2:
            return False
    return True

def exercise2():
    dna_sample_1 = random_dna_list(10)                      
    dna_sample_2 = random_dna_list(10)                      
    dna_sample_1_comp = create_complementary(dna_sample_1)  

    print("dna_sample_1:", dna_sample_1)                    
    print("dna_sample_2:", dna_sample_2)
    print("dna_sample_1_comp:", dna_sample_1_comp)

    if is_complementary(dna_sample_1, dna_sample_2):
        print("dna_sample_1 e dna_sample_2 sono complementari.")
    else:
        print("dna_sample_1 e dna_sample_2 non sono complementari.")

    if is_complementary(dna_sample_1, dna_sample_1_comp):
        print("dna_sample_1 e dna_sample_1_comp sono complementari.")
    else:
        print("dna_sample_1 e dna_sample_1_comp non sono complementari.")

    if is_complementary(dna_sample_2, dna_sample_1_comp):
        print("dna_sample_2 e dna_sample_1_comp sono complementari.")
    else:
        print("dna_sample_2 e dna_sample_1_comp non sono complementari.")

exercise2()
