#include <bits/stdc++.h>
using namespace std;

extern "C"{

    string binary_value(int val){
        string bin = "";
        char ch;
        int rem;
        while(val){
            rem = val%2;
            ch = '0'+rem;
            bin+=ch;
            val = (val/2);
        }
        reverse(bin.begin(),bin.end());
        return bin;
    }


    string trifid(string key){
        vector<vector<vector<char>>>trifid_cypher_mat(3,vector<vector<char>>(3,vector<char>(3,' ')));
        

        // initialize the values of all the matrix

        string KEY_VALUE = "V$QAWSEDRFTGYHUJIKOLPZMXNCB";
        int ind = 0;
        for(int k=0;k<3;k++){
            for(int i=0;i<3;i++){
                for(int j=0;j<3;j++){
                    trifid_cypher_mat[k][i][j]=KEY_VALUE[ind];
                    ind++;
                }
            }
        }

        string generated_trifid_cypher="";

        for(char c:key){
            bool find = false;
            int ind_val;
            for(int i=0;i<3;i++){
                for(int j=0;j<3;j++){
                    for(int k=0;k<3;k++){
                        if(trifid_cypher_mat[i][j][k]=c){
                            ind_val=i+1;
                            ind_val= ind_val*10+j+1;
                            ind_val=ind_val*10+k+1;
                            find=true;
                        }
                        if(find) break;
                    }
                    if(find) break;
                }
                if(find) break;
            }

            string get_binary = binary_value(ind_val);

            generated_trifid_cypher+=get_binary;

        }

        return generated_trifid_cypher;

    }
}